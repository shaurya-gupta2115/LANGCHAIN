from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import os 
load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')
embeddings = GoogleGenerativeAIEmbeddings(model="text-embedding-004", dimensions=32, api_key=api_key)
sentence = "hi how are you? "
vector = embeddings.embed_query(sentence)
print(str(vector))
