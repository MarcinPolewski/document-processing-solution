from pydantic.types import SecretStr
from pydantic.fields import Field
from pydantic_settings.main import SettingsConfigDict
from pydantic_settings import BaseSettings

class JwtCreationConfig(BaseSettings):
    public_key_path: str
    private_key_path: str
    issuer: str
    audience: str
    algorithm: str
    token_expiration_minutes: int = Field(..., gt=0, description="Token expiration time in minutes")

    model_config = SettingsConfigDict(env_file="/run/secrets/jwt_creation", env_prefix="JWT_")
    
    @property
    def public_key(self) -> str:
        with open(self.public_key_path, 'r') as f:
            return f.read()
    
    @property
    def private_key(self) -> str:
        with open(self.private_key_path, 'r') as f:
            return f.read()

class AuthDatabaseConfig(BaseSettings):
    login_path: str
    password_path: str
    host: str
    port: int 
    database_name: str

    model_config = SettingsConfigDict(env_file="/run/secrets/auth_database_env", env_prefix="AUTH_DB_")
    
    @property
    def login(self) -> str:
        with open(self.login_path, 'r') as f:
            return f.read().strip()
    
    @property
    def password(self) -> str:
        with open(self.password_path, 'r') as f:
            return f.read().strip()

    @property
    def database_url(self) -> str:
        return f"postgresql+asyncpg://{self.login}:{self.password}@{self.host}:{self.port}/{self.database_name}"