from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Set your OpenRouter API key in the .env file as OPENROUTER_API_KEY
api_key = os.getenv("OPENROUTER_API_KEY")

model = ChatOpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    model="meta-llama/llama-3.3-70b-instruct",
)

response = model.invoke("Who is the prime minister of India?")
print(response.content)
