from dependency_injector import containers, providers
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from sqlalchemy.ext.asyncio.session import async_sessionmaker
from contextlib import asynccontextmanager

from app_config import AppConfig
from core.infrastructure.file_metadata_storage_client import FileMetadataStorageClient
from core.service.file_metadata_storage_service import FileMetadataService
from auth.jwt_validation_servcie import JwtValidationService
from auth.config import JwtConfig
from auth.authorization_context import AuthorizationContext
from core.config import FileMetadataStorageConfig


@asynccontextmanager
async def manage_file_metadata_db_engine(config: FileMetadataStorageConfig) -> AsyncEngine:
    engine = create_async_engine(config.database_url, echo=True, future=True)
    yield engine
    await engine.dispose()


@asynccontextmanager
async def manage_session_factory(db_engine: AsyncEngine):
    async_session_factory = async_sessionmaker(bind=db_engine, expire_on_commit=False)
    yield async_session_factory


class Container(containers.DeclarativeContainer):
    app_config = providers.Singleton(AppConfig)
    file_metadata_config = providers.Singleton(FileMetadataStorageConfig)
    jwt_config = providers.Singleton(JwtConfig)

    authorization_context = providers.Singleton(AuthorizationContext)
    jwt_validation_service = providers.Singleton(JwtValidationService, jwt_config=jwt_config)

    db_engine = providers.Resource(
        manage_file_metadata_db_engine,
        config=file_metadata_config
    )

    session_factory = providers.Resource(
        manage_session_factory,
        db_engine=db_engine
    )

    file_metadata_client = providers.Singleton(
        FileMetadataStorageClient,
        db_url=file_metadata_config.provided.database_url
    )

    file_metadata_service = providers.Singleton(
        FileMetadataService,
        db_client=file_metadata_client
    )


def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['core.api.router'])
    container.wire(modules=['__main__'])
