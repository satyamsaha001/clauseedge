from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    llm_model: str = "llama3.2"
    ollama_base_url: str = "http://host.docker.internal:11434"


settings = Settings()
