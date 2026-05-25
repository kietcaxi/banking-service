from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    intent_service_host: str = "localhost"
    intent_service_port: int = 50051
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "gpt-oss:20b"

    class Config:
        env_file = ".env"

settings = Settings()