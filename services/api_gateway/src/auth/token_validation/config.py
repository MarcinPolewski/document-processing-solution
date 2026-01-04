from pydantic.fields import Field
from pydantic_settings.main import SettingsConfigDict
from pydantic_settings import BaseSettings
from pydantic import BaseModel

class JwtConfig(BaseSettings):
    public_key: str
    issuer: str
    audience: str
    algorithm: str

    model_config = SettingsConfigDict(env_file=".env", env_prefix="JWT_") 