from pydantic_settings import BaseSettings
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class OpenAiConfig(BaseSettings):
    api_key: str 
    model_name: str = Field(default="gpt-3.5-turbo")
    temperature: float = Field(default=0.0)

    model_config = SettingsConfigDict(env_file="/run/secrets/open_ai_config", env_prefix="OPENAI_")     



class AppConfig(BaseSettings):
    port: int = 8000
    host: str = "0.0.0.0"

    model_config = SettingsConfigDict(env_file="/run/secrets/chat_interface_config", env_prefix="APP_") 
    
    # model_config = SettingsConfigDict(env_file="/run/secrets/doc_ingestion_app_config", env_prefix="APP_") 


class ApiGatewayServiceConfig(BaseSettings):
    base_url: str = Field(default="http://api-gateway-service:8000")
    port: int = Field(default=8000)

    model_config = SettingsConfigDict(env_file=".env.api_gateway_service", env_prefix="API_GATEWAY_SERVICE_")

    @property 
    def login_url(self) -> str:
        return f"{self.base_url}/auth/login"

    @property
    def register_url(self) -> str:
        return f"{self.base_url}/auth/register"

    @property
    def csrf_token_url(self) -> str:
        return f"{self.base_url}/auth/csrf-token"

    @property 
    def find_chunks_url(self) -> str:
        return f"{self.base_url}/documents/find_chunks"