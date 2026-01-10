from pydantic_settings import BaseSettings, SettingsConfigDict


class BlobStorageConfig(BaseSettings):
    upload_url: str = "blobstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file="/run/secrets/blob_storage_connection_config", env_prefix="BLOB_STORAGE_")


class VectorStorageConfig(BaseSettings):
    api_url: str = "vectorstorage/upload"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file="/run/secrets/vector_storage", env_prefix="VECTOR_STORAGE_")


class FileMetadataStorageConfig(BaseSettings):
    base_url: str = "filemetadatastorage/upload"
    timeout: int = 30

    model_config = SettingsConfigDict(
        env_file="/run/secrets/file_metadata_storage_config",
        env_prefix="FILE_METADATA_STORAGE_"
    )
