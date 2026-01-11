from pydantic_settings import BaseSettings
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class OpenAiConfig(BaseSettings):
    api_key: str 
    model_name: str = Field(default="gpt-3.5-turbo")
    temperature: float = Field(default=0.0)

    model_config = SettingsConfigDict(env_file=".env.openai", env_prefix="OPENAI_")     



class AppConfig(BaseSettings):
    port: int = 8000
    host: str = "0.0.0.0"

    model_config = SettingsConfigDict(env_file=".env.app", env_prefix="APP_") 
    
    # model_config = SettingsConfigDict(env_file="/run/secrets/doc_ingestion_app_config", env_prefix="APP_") 


