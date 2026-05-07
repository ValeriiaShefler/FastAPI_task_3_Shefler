from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    #настройки подключения к базе данных
    DB_HOST: str = "db"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DB_NAME: str = "shefler_students_db"  #моя база данных
    
    # настройки приложения
    APP_NAME: str = "SheflerStudentsAPI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()