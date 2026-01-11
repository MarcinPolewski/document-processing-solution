from service_layer.agent_service import AgentService
from config import AppConfig, OpenAiConfig
from dependency_injector import containers, providers
from dependency_injector.wiring import Provide, inject

class Container(containers.DeclarativeContainer):
    app_config = providers.Singleton(AppConfig)
    open_ai_config = providers.Singleton(OpenAiConfig)

    agent_service = providers.Singleton(AgentService, openai_config=open_ai_config)

def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['api.chainlit_interface'])
    container.wire(modules=['__main__'])
    container.wire(modules=['service_layer.agent_service'])

@inject
def get_service(agent_service: AgentService = Provide[Container.agent_service]) -> AgentService:
    return agent_service
