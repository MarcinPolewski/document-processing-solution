from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    port: int = 8000
    host: str = "0.0.0.0"
    
    model_config = SettingsConfigDict(env_file="/run/secrets/doc_ingestion_app_config", env_prefix="APP_") 