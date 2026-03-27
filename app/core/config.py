from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./hiring.db"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()
