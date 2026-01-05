from pydantic.types import SecretStr
from pydantic.fields import Field
from pydantic_settings.main import SettingsConfigDict
from pydantic_settings import BaseSettings

class JwtCreationConfig(BaseSettings):
    public_key: str
    private_key: str
    issuer: str
    audience: str
    algorithm: str
    token_expiration_minutes: int = Field(..., gt=0, description="Token expiration time in minutes")

    model_config = SettingsConfigDict(env_file="/run/secrets/jwt_creation", env_prefix="JWT_")
    

class AuthDatabaseConfig(BaseSettings):
    login: str
    password: str
    host: str
    port: int 
    database_name: str

    model_config = SettingsConfigDict(env_file="/run/secrets/auth_database_env", env_prefix="AUTH_DB_")

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.login}:{self.password}@{self.host}:{self.port}/{self.database_name}"