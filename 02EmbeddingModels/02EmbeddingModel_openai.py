from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions = 32)

sentence = "hi how are you? "

vector = embeddings.embed_query(sentence)

print(str(vector))