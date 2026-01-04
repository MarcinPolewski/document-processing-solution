from pydantic_settings import BaseSettings, SettingsConfigDict

class BlobStorageConfig(BaseSettings):
    upload_url: str = "blobstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file=".blob_storage_env", env_prefix="BLOB_STORAGE_")

class VectorStorageConfig(BaseSettings):
    api_url: str = "vectorstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file=".vector_storage_env", env_prefix="VECTOR_STORAGE_")

