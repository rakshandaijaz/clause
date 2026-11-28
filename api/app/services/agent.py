from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from app.services.chat import RAG

llm=init_chat_model(
    model="gemma3:1b",
    model_provider="ollama",
    temprature=0.1,
    api_key=""
)

agent=create_agent(
    model=llm,
    tools=[],
    system_prompt='you are helpful ai'

)
query=input("Query:")
messages=[
    {"role":"user", "content":""}
]
response=agent.invoke({"messages":[HumanMessages(content=query)]})
print(response["messages"][-1].text)