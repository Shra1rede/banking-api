from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_NAME: str = "banking_db"
    DB_USERNAME: str = "root"
    DB_PASSWORD: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
