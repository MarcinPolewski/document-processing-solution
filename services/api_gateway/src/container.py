from core.config import DocumentDigestionServiceConfig
from core.infrastructure.file_digestion_client.httpx_file_digestion_client import HttpxFileDigestionClient
from core.infrastructure.file_digestion_client.file_digestion_client import FileDigestionClient
from auth.token_creation.config import AuthDatabaseConfig
from auth.token_creation.infrastructure.repositories.user_repository import UserRepositoryFactory
from contextlib import asynccontextmanager
from auth.token_creation.infrastructure.repositories.user_repository import UserRepository
from auth.token_creation.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWorkFactory
from auth.token_creation.service_layer.authentication_service import AuthenticationService
from auth.token_creation.service_layer.jwt_token_service import JwtCreationService
from core.config import DocumentIngestionServiceConfig
from xml.dom.minidom import Document
from core.infrastructure.file_ingestion_client.http_file_ingestion_client import HttpFileIngestionClient
from core.service_layer.file_service import FileService
from auth.token_validation.authorization_context import AuthorizationContext
from auth.token_validation.jwt_validation_servcie import JwtValidationService
from auth.token_validation.config import JwtConfig
from auth.token_creation.config import JwtCreationConfig
from app_config import AppConfig
from argon2 import PasswordHasher
from core.infrastructure.file_metadata_client.http_file_metadata_client import HttpFileMetadataClient
from core.config import FileMetadataServiceConfig

from dependency_injector import containers, providers

import sqlalchemy
from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncEngine


@asynccontextmanager
async def manage_auth_db_engine(config: AuthDatabaseConfig):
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
    token_creation_config = providers.Singleton(
        JwtCreationConfig
    )
    token_validation_config = providers.Singleton(
        JwtConfig
    )
    auth_database_config = providers.Singleton(
        AuthDatabaseConfig
    )
    document_ingestion_service_config = providers.Singleton(DocumentIngestionServiceConfig)
    file_metadata_service_config = providers.Singleton(FileMetadataServiceConfig)

    document_digestion_service_config = providers.Singleton(DocumentDigestionServiceConfig)
    app_config = providers.Singleton(AppConfig)
    jwt_validation_service = providers.Singleton(
        JwtValidationService,
        jwt_config=token_validation_config
    )
    authorization_context = providers.Singleton(AuthorizationContext)

    file_ingestion_client = providers.Singleton(
        HttpFileIngestionClient,
        document_ingestion_service_config=document_ingestion_service_config,
        authorization_context=authorization_context
    )

    file_metadata_client = providers.Singleton(
        HttpFileMetadataClient,
        file_metadata_service_config=file_metadata_service_config,
        authorization_context=authorization_context
    )

    file_digestion_client = providers.Singleton(
        HttpxFileDigestionClient,
        document_digestion_service_config=document_digestion_service_config,
        authorization_context=authorization_context
    )

    file_service = providers.Singleton(
        FileService,
        file_ingestion_client=file_ingestion_client,
        file_digestion_client=file_digestion_client,
        file_metadata_client=file_metadata_client
    )

    jwt_creation_service = providers.Singleton(
        JwtCreationService,
        jwt_config=token_creation_config)

    db_engine = providers.Resource(
        manage_auth_db_engine,
        config=auth_database_config
    )
    session_factory = providers.Resource(manage_session_factory, db_engine=db_engine)
    user_repository_factory = providers.Factory(UserRepositoryFactory)

    unit_of_work_factory = providers.Factory(
        SqlAlchemyUnitOfWorkFactory,
        session_factory=session_factory,
        user_repository_factory=user_repository_factory,
    )

    password_hasher = providers.Singleton(
        PasswordHasher
    )

    authentication_service = providers.Singleton(
        AuthenticationService,
        unit_of_work_factory=unit_of_work_factory,
        jwt_service=jwt_creation_service,
        password_hasher=password_hasher,
    )


def inject_dependencies():
    container = Container()
    container.wire(modules=['core.api.files', "auth.token_creation.api.router", "__main__"])
