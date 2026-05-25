from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ollama_base_url: str = "http://localhost:11434"
    intent_model_name: str = "gpt-oss:20b"
    grpc_port: int = 50051

    class Config:
        env_file = ".env"

settings = Settings()