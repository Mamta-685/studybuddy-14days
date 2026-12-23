# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# #load environment variables from .env 
# load_dotenv()

# def get_llm(temperature=0.3):
#     llm = ChatGroq(
#         model ="openai/gpt-oss-120b",
#         temperature=temperature,
#         api_key=os.getenv("GROQ_API_KEY")
#     )
#     return llm



import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            temperature=temperature,
            api_key=os.getenv("GROQ_API_KEY")
        )

    elif provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature
        )

    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {provider}")
