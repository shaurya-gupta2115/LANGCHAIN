from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Set your OpenRouter API key in the .env file as OPENROUTER_API_KEY
api_key = os.getenv("OPENROUTER_API_KEY")

model = ChatOpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    model="meta-llama/llama-3.3-70b-instruct",
)

message = [SystemMessage(content = 'you are good girlfriend'), HumanMessage(content = 'how are you?')]

result = model.invoke(message)
message.append(AIMessage(content=result.content))

print(result.content)

