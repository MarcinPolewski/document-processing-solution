from pydantic_settings import BaseSettings, SettingsConfigDict


class DocumentIngestionServiceConfig(BaseSettings):
    service_url: str
    api_key: str

    model_config = SettingsConfigDict(env_file="/run/secrets/document_ingestion_connection_config", env_prefix="DOC_INGEST_")


class FileMetadataServiceConfig(BaseSettings):
    service_url: str

    model_config = SettingsConfigDict(
        env_file="/run/secrets/file_metadata_connection_config",
        env_prefix="FILE_METADATA_",
    )
