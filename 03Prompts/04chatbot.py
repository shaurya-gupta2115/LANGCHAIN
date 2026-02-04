
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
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

chat_history = [(SystemMessage(content= "use less token to answer"))]


while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        break
    
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)
    
    print("AI : " + result.content )
    chat_history.append(AIMessage(content=result.content))
    

print(chat_history)