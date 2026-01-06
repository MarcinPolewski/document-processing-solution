from pydantic_settings import BaseSettings, SettingsConfigDict


class VectorStorageConfig(BaseSettings):
    login: str
    password: str
    host: str
    port: int 
    database_name: str

    model_config = SettingsConfigDict(env_file="/run/secrets/vector_database_env", env_prefix="VECT_DB_")

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.login}:{self.password}@{self.host}:{self.port}/{self.database_name}"


