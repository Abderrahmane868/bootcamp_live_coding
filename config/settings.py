from pydantic_settings import SettingsConfigDict, BaseSettings
from pydantic import SecretStr

class Settings(BaseSettings):
  model_config=SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8"
  )
  database_url : SecretStr 
  secret_key : SecretStr
  algorithm : str 
  env :str
settings = Settings()
