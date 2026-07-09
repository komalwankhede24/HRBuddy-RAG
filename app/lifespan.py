from contextlib import asynccontextmanager
from fastapi import FastAPI
from .services.embeddings import init_embedding_model, init_llm, init_vector_store
from .config import settings
from .services.db import init_db

@asynccontextmanager
async def lifespan(app:FastAPI):
    embedding = init_embedding_model(settings.embedding_model_name)
    llm = init_llm(settings.llm_model_name)
    vector_store = init_vector_store(embedding, settings.chroma_persist_directory)
    client = init_db(settings.DATABASE_URL)

    app.state.client = client
    app.state.vector_store = vector_store
    app.state.llm = llm

    yield
    client.close()
    print("server is stop")
