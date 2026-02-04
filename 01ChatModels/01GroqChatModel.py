from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Initialize the model with the desired temperature
model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)


def get_weather_agent(city: str) -> str:
    """Get the weather for a given city"""
    return f"The weather in {city} is sunny "


agent = create_agent(
    model=model, tools=[get_weather_agent], system_prompt="You are a weather temperature assistant"
)

msgs = {"messages": [("human", "What is the avg temperature in New York City?")]}
response = agent.invoke(msgs)
print(response["messages"][-1].content)
