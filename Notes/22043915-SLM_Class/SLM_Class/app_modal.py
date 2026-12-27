"""Modal deployment of the chatbot UI. The model is already served by an
existing Modal endpoint; this file only hosts the Gradio UI (app.py: build_demo).

Setup (once):   pip install modal && modal setup
Dev (temp URL): modal serve app_modal.py
Deploy:         modal deploy app_modal.py
"""

import modal

# TODO: paste your endpoint's base URL from the Modal dashboard (no trailing slash,
# no "/v1"). Check it with: curl <ENDPOINT_URL>/v1/models
ENDPOINT_URL = "https://sreeram-kalluri--ep-slm-chatbot-server.us-west.modal.direct"
# Must match the model id returned by /v1/models.
MODEL_NAME = "slm-chatbot"

app = modal.App("slm-chatbot")

ui_image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install(
        "gradio>=6.33.1",
        "langchain>=1.7.0",
        "langchain-core>=1.9.5",
        "langchain-openai>=1.8.10",
        "fastapi[standard]",
    )
    .add_local_python_source("app")  # ships app.py into the container
)


@app.function(image=ui_image, scaledown_window=5 * 60)
@modal.concurrent(max_inputs=50)
@modal.asgi_app()
def ui():
    import gradio as gr
    from fastapi import FastAPI

    from app import build_demo  # imported here: only the container needs it

    demo = build_demo(base_url=ENDPOINT_URL + "/v1", model=MODEL_NAME)
    return gr.mount_gradio_app(app=FastAPI(), blocks=demo.queue(), path="/")
