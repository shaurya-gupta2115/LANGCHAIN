from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

load_dotenv()


#multi turn ke liye chatprompttemplate use karte hai and single turn ke liye prompttemplate use karte hai
template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful {domain} assistant."),
        ("human", "Give me little info about {topic} in technology."),
    ]
)


model = ChatGoogleGenerativeAI(model="gemini-flash-latest")

# Build a chain that ensures plain string output
chain = template | model | StrOutputParser()
inputs = {"domain": "research", "topic": "LangChain"}

print("Streaming response:\n")
for chunk in chain.stream(inputs):
    print(chunk, end="", flush=True)

# Optionally show the final collected text
# print("\n\nFinal response (non-streamed):\n")
# result = chain.invoke(inputs)
# print(result)
