from pydantic_settings import BaseSettings, SettingsConfigDict



class Settings(BaseSettings):
    APP_NAME: str
    DATABASE_URL: str
    REDIS_URL: str
    OPENAI_API_KEY: str | None=None
    LLAMA_API: str | None=None

    model_config = SettingsConfigDict(
        extra='ignore', env_file='.env'
    )

settings = Settings()

