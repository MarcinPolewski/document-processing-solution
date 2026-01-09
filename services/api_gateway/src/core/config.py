from pydantic_settings import BaseSettings, SettingsConfigDict

class DocumentIngestionServiceConfig(BaseSettings):
    service_url: str

    model_config = SettingsConfigDict(env_file="/run/secrets/document_ingestion_connection_config", env_prefix="DOC_INGEST_")


class DocumentDigestionServiceConfig(BaseSettings):
    service_url: str

    model_config = SettingsConfigDict(env_file="/run/secrets/document_digestion_connection_config", env_prefix="DOC_DIGEST_")

    @property 
    def find_chunks_url(self)->str:
        return self.service_url +'find-chunks/'