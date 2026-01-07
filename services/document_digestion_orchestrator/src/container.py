from core.config import VectorStorageConfig
from core.config import BlobStorageConfig
from core.infrastructure.blob_storage_client.blob_storage_client_impl import BlobStorageClientImpl
from core.infrastructure.vector_storage_client.vector_storage_client_impl import VectorStorageClientImpl
from dependency_injector import containers, providers
from core.service_layer.digestion_service import DigestionService
from auth.jwt_validation_servcie import JwtValidationService
from docling.document_converter import DocumentConverter
from core.infrastructure.embedding_model.sentence_transformers_embedding_model import (
    SentenceTransformersEmbeddingModel,
)
from auth.config import JwtConfig
from auth.authorization_context import AuthorizationContext
from app_config import AppConfig

class Container(containers.DeclarativeContainer):
    # JWT Token Service
    app_config = providers.Singleton(AppConfig)
    jwt_config = providers.Singleton(JwtConfig)
    blob_storage_client = providers.Singleton(BlobStorageConfig)
    vector_storage_client_config = providers.Singleton(VectorStorageConfig)

    authorization_context = providers.Singleton(AuthorizationContext)
    jwt_validation_service = providers.Singleton(JwtValidationService, jwt_config=jwt_config)
    
    vector_store = providers.Singleton(VectorStorageClientImpl, vector_storage_client_config=vector_storage_client_config, authorization_context=authorization_context)
    blob_storage = providers.Singleton(BlobStorageClientImpl, blob_storage_client=blob_storage_client, authorization_context=authorization_context)

    docling = providers.Singleton(DocumentConverter)


    embedding_model = providers.Singleton(SentenceTransformersEmbeddingModel)

    digestion_service = providers.Singleton(
        DigestionService,
        embedding_service=embedding_model,
        vector_storage_client=vector_store,
        blob_storage_client=blob_storage,

    )



def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['core.api.router'])
    container.wire(modules=['__main__'])