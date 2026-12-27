from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from openai import OpenAI, OpenAIError
from pydantic import SecretStr
import gradio as gr

# Edit this to change the chatbot's personality.
PERSONA = (
    "You are a friendly teaching assistant. Answer briefly and clearly. "
)

# Local defaults: Docker Model Runner speaks the OpenAI API.
# Run first: docker model pull qwen2.5:0.5B-F16
LOCAL_BASE_URL = "http://localhost:12434/engines/v1"
LOCAL_MODEL = "qwen2.5:0.5B-F16"


def build_demo(base_url: str = LOCAL_BASE_URL, model: str = LOCAL_MODEL) -> gr.Interface:
    """Build the chatbot UI for any OpenAI-compatible endpoint."""
    # Step 1: Ask the server which models it offers; these fill the dropdown.
    # If the server can't be reached, fall back to the default model name.
    try:
        client = OpenAI(base_url=base_url, api_key="not-needed")
        available = [m.id for m in client.models.list()] or [model]
    except Exception:
        available = [model]
    default = model if model in available else available[0]

    # Step 2: The prompt = persona + past messages + the new question.
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", PERSONA),
            MessagesPlaceholder("history"),
            ("human", "{question}"),
        ]
    )

    # Step 3: Streaming + UI. Memory lives in gr.State, so it is per browser session.
    def chat(selected_model, message, history):
        history = history or []
        # The dropdown value IS the model name sent to the server.
        llm = ChatOpenAI(
            base_url=base_url,
            api_key=SecretStr("not-needed"),  # the server ignores it, but a value is required
            model=selected_model,
        )
        # The LCEL chain. The "|" pipes each step's output into the next.
        chain = prompt | llm | StrOutputParser()
        reply = ""
        try:
            for chunk in chain.stream({"history": history, "question": message}):
                reply += chunk
                yield reply, history
        except (OpenAIError, ConnectionError, TimeoutError) as e:
            # Show a readable message instead of a stack trace; keep history unchanged.
            status = getattr(e, "status_code", None) or getattr(
                getattr(e, "response", None), "status_code", None
            )
            if status in (502, 503, 504):
                msg = "The model server is unavailable (it may be starting up). Please try again in a minute."
            elif isinstance(e, (ConnectionError, TimeoutError)) or "Connection" in type(e).__name__:
                msg = "Could not reach the model server. Please check it is running and try again."
            else:
                msg = f"Something went wrong ({type(e).__name__}). Please try again."
            yield (reply + "\n\n" if reply else "") + msg, history
            return
        yield reply, history + [HumanMessage(message), AIMessage(reply)]

    return gr.Interface(
        fn=chat,
        inputs=[
            gr.Dropdown(choices=available, value=default, label="Model"),
            gr.Textbox(label="You", lines=2),
            gr.State([]),
        ],
        outputs=[gr.Textbox(label="Bot"), gr.State()],
        title="Chatbot",
    )


if __name__ == "__main__":
    build_demo().launch(share=True)  # share=True gives a temporary public link for testing
