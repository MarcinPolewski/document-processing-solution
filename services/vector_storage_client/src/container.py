from dependency_injector import containers, providers
from auth.jwt_validation_servcie import JwtValidationService
from auth.config import JwtConfig
from auth.authorization_context import AuthorizationContext
from app_config import AppConfig

class Container(containers.DeclarativeContainer):
    # JWT Token Service
    app_config = providers.Singleton(AppConfig)
    jwt_config = providers.Singleton(JwtConfig)

    authorization_context = providers.Singleton(AuthorizationContext)
    jwt_validation_service = providers.Singleton(JwtValidationService, jwt_config=jwt_config)
    

def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['core.api.router'])
    container.wire(modules=['__main__'])