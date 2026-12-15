from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "VeriSight AI"
    app_env: str = "development"
    log_level: str = "INFO"
    llm_provider: str = "deterministic"
    openai_api_key: str = ""
    gemini_api_key: str = ""

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
