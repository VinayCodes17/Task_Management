from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env" , extra="ignore")
    #extra="ignore" takes only those variable from .env which are written bellow
    SQL_CONNECTION:str 

settings = Settings() 