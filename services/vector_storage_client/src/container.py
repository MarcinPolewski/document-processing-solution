from core.infrastructure.repositories.sql_alchemy_chunk_repository import ChunkRepositoryFactory
from sqlalchemy.ext.asyncio.engine import create_async_engine
from sqlalchemy.ext.asyncio.session import async_sessionmaker
from sqlalchemy.ext.asyncio.engine import AsyncEngine
from contextlib import asynccontextmanager
from core.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWorkFactory
from core.service_layer.chunk_service import ChunkService
from dependency_injector import containers, providers
from auth.jwt_validation_servcie import JwtValidationService
from auth.config import JwtConfig
from auth.authorization_context import AuthorizationContext
from app_config import AppConfig
from core.config import VectorStorageConfig

@asynccontextmanager
async def manage_auth_db_engine(config: VectorStorageConfig):
    engine = create_async_engine(config.database_url, echo=True, future=True)
    yield engine
    await engine.dispose()

@asynccontextmanager
async def manage_session_factory(db_engine: AsyncEngine):
    async_session_factory = async_sessionmaker(
        bind=db_engine,
        expire_on_commit=False,
    )
    yield async_session_factory

class Container(containers.DeclarativeContainer):
    # JWT Token Service
    app_config = providers.Singleton(AppConfig)
    jwt_config = providers.Singleton(JwtConfig)
    vector_db_config = providers.Singleton(VectorStorageConfig)

    authorization_context = providers.Singleton(AuthorizationContext)
    jwt_validation_service = providers.Singleton(JwtValidationService, jwt_config=jwt_config)


    db_engine = providers.Resource(
        manage_auth_db_engine,
        config = vector_db_config
    )
    session_factory = providers.Resource(manage_session_factory, db_engine=db_engine)
    chunk_repository_factory = providers.Factory(ChunkRepositoryFactory)

    unit_of_work_factory = providers.Factory(
        SqlAlchemyUnitOfWorkFactory,
        session_factory=session_factory,
        chunk_repository_factory=chunk_repository_factory,
    )
    chunk_service = providers.Singleton(
        ChunkService, unit_of_work_factory=unit_of_work_factory
    )

def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['core.api.router'])
    container.wire(modules=['__main__'])