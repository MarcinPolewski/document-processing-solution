from pydantic.fields import Field
from pydantic_settings.main import SettingsConfigDict
from pydantic_settings import BaseSettings
from pydantic import BaseModel

class JwtConfig(BaseSettings):
    public_key_path: str
    issuer: str
    audience: str
    algorithm: str

    model_config = SettingsConfigDict(env_file=".env.jwt_validation", env_prefix="JWT_")

    @property
    def public_key(self) -> str:
        with open(self.public_key_path, 'r') as f:
            return f.read() 