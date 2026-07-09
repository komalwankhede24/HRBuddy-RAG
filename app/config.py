from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    GOOGLE_API_KEY: str
    DATABASE_URL: str

    chroma_persist_directory: str = "./chroma_db"
    llm_model_name: str = "gemini-2.5-flash"
    embedding_model_name: str = "gemini-embedding-001"

    model_config = SettingsConfigDict(
        env_file=".env"
    )
    
settings = Settings()