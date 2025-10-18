from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI()

messages = [
    SystemMessage(content = 'You are a helpful assistant'),
    HumanMessage(content= 'Tell me about loc vs iloc')
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))
print(messages)