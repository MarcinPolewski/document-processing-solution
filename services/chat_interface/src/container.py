from infrastructure.api_gateway_client.httpx_api_gateway_client import HttpxAPIGatewayClient
from service_layer.agent_service import AgentService
from service_layer.auth_service import AuthService
from config import AppConfig, OpenAiConfig, ApiGatewayServiceConfig
from dependency_injector import containers, providers
from dependency_injector.wiring import Provide, inject

class Container(containers.DeclarativeContainer):
    app_config = providers.Singleton(AppConfig)
    open_ai_config = providers.Singleton(OpenAiConfig)
    api_gateway_service_config = providers.Singleton(ApiGatewayServiceConfig)

    api_gateway_client = providers.Singleton(HttpxAPIGatewayClient, api_gateway_service_config=api_gateway_service_config)

    agent_service = providers.Singleton(AgentService, openai_config=open_ai_config, api_gateway_client=api_gateway_client)
    auth_service = providers.Singleton(AuthService, api_gateway_client=api_gateway_client)

def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['api.chainlit_interface'])
    container.wire(modules=['__main__'])
    container.wire(modules=['service_layer.agent_service'])

@inject
def get_agent_service(agent_service: AgentService = Provide[Container.agent_service]) -> AgentService:
    return agent_service

@inject 
def get_auth_service(auth_service: AuthService = Provide[Container.auth_service]) -> AuthService:
    return auth_service