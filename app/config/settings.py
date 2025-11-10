from pydantic import BaseSettings

class Settings(BaseSettings):
    CONNECT_TIMEOUT: int = 5
    READ_TIMEOUT: int = 30
    ENABLE_RETRY: bool = True

    class Config:
        env_file = ".env"

settings = Settings()