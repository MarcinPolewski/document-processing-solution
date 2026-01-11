from pydantic_settings import BaseSettings, SettingsConfigDict


class BlobStorageConfig(BaseSettings):
    base_url: str = "blobstorage/"
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file="/run/secrets/blob_storage_connection_config", env_prefix="BLOB_STORAGE_")

    @property
    def upload_url(self) -> str:
        return self.base_url + "uploadFile/"


class VectorStorageConfig(BaseSettings):
    base_url: str
    timeout: int = 30  # seconds

    model_config = SettingsConfigDict(env_file="/run/secrets/vector_storage", env_prefix="VECTOR_STORAGE_")

    @property
    def upload_url(self) -> str:
        return self.base_url + "upload"

    @property
    def get_chunks_by_embedding_url(self) -> str: 
        return self.base_url + "get-chunks-by-embedding"


class FileMetadataStorageConfig(BaseSettings):
    base_url: str = "filemetadatastorage/upload"
    timeout: int = 30

    model_config = SettingsConfigDict(
        env_file="/run/secrets/file_metadata_storage_config",
        env_prefix="FILE_METADATA_STORAGE_"
    )
