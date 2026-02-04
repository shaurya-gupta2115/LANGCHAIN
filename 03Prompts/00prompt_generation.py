from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Specify a supported Gemini model variant
model = ChatGoogleGenerativeAI(model="gemini-flash-latest")

template0 = PromptTemplate(
    template="Give 5 synonymous names of {name}", input_variables=["name"]
)

prompt0 = template0.format(name="Shaurya Gupta")
# dekho agar yaha pr hum invoke use krte to wo PromptValue return krta hai jo ki model accept nhi krta hai gemini 
#gemini expect krta hai ki jo bhi aye wo string ho ya fir list of messages ho ->  isliye hum direct prompt ko pass kr rhe hai invoke me
#agar invoke hi use krna hai to hume prompt ko string me convert krna padega using str(prompt0) ya prompt0.to_string() but yaha pr hum direct prompt0 pass kr rhe hai kyuki wo string me convert ho jayega automatically invoke ke andar

result = model.invoke(prompt0) 

print(result.content)
