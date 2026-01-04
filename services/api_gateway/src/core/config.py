from pydantic_settings import BaseSettings, SettingsConfigDict

class DocumentIngestionServiceConfig(BaseSettings):
    service_url: str
    api_key: str

    model_config = SettingsConfigDict(env_file=".doc-ingest-env", env_prefix="DOC_INGEST_")

    @property
    def ingest_url(self) -> str:
        return f"{self.service_url}/ingest"

    @property
    def digest_url(self) -> str:
        return f"{self.service_url}/digest"