from pydantic_settings import BaseSettings, SettingsConfigDict


class FileMetadataStorageConfig(BaseSettings):
    login: str
    password: str
    host: str
    port: int
    database_name: str

    model_config = SettingsConfigDict(env_file="/run/secrets/file_metadata_env", env_prefix="FILE_METADATA_DB_")

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.login}:{self.password}@{self.host}:{self.port}/{self.database_name}"
