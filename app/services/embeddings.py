from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from app.config import settings


def init_embedding_model(model_name: str):
    return GoogleGenerativeAIEmbeddings(model=model_name,google_api_key=settings.GOOGLE_API_KEY)

def init_llm(model_name: str):
    return ChatGoogleGenerativeAI(model=model_name)


def init_vector_store(embedding_function, chroma_persist_directory):
    Path(chroma_persist_directory).mkdir(parents=True, exist_ok=True)
    return Chroma(persist_directory=chroma_persist_directory, embedding_function=embedding_function)
