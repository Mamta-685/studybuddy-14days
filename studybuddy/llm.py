import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

#load environment variables from .env 
load_dotenv()

def get_llm(temperature=0.3):
    llm = ChatGroq(
        model ="openai/gpt-oss-120b",
        temperature=temperature,
        api_key=os.getenv("GROQ_API_KEY")
    )
    return llm