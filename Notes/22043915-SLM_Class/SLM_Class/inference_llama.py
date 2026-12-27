from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(
    base_url = 'http://localhost:12434/engines/llama.cpp/v1',
    api_key ='not-required',   
    model = 'qwen2.5:0.5B-F16'
)

print('LLM Info\n', llm)

prompt = ChatPromptTemplate(
    [
        SystemMessage('Respond to user queries concisely'),
        HumanMessage('What is a Small language model?')
    ]
)

result = llm.invoke([ SystemMessage('Respond to user queries concisely'),
                     HumanMessage('What is a Small language model'), 
                     ])
print('Result\n', result.content)