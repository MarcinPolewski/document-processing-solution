from pydantic_settings import BaseSettings, SettingsConfigDict

class BlobStorageConfig(BaseSettings):
    upload_url: str = "blobstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file=".blob_storage_env", env_prefix="BLOB_STORAGE_")

class VectorStorageConfig(BaseSettings):
    api_url: str = "vectorstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file=".vector_storage_env", env_prefix="VECTOR_STORAGE_")

class AppConfig(BaseSettings):
    port: int = 8000
    host: str = "0.0.0.0"
    
    model_config = SettingsConfigDict(env_file=".app_env", env_prefix="APP_") 