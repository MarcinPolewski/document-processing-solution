from core.infrastructure.blob_storage_client.blob_storage_client_impl import BlobStorageClientImpl
from core.infrastructure.vector_storage_client.vector_storage_client_impl import VectorStorageClientImpl
from dependency_injector import containers, providers
from core.service_layer.ingestion_service import IngestionService
from core.service_layer.conversion_service import ConversionService
from auth.jwt_token_servcie import JWTTokenService
from docling.document_converter import DocumentConverter
from core.infrastructure.converter.docling_converter import DoclingConverter
from core.service_layer.chunking_service import ChunkingService
from core.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from core.infrastructure.embedding_model.sentence_transformers_embedding_model import (
    SentenceTransformersEmbeddingModel,
)
from core.service_layer.embeding_service import EmbeddingService
from auth.config import JwtConfig
from auth.authorization_context import AuthorizationContext
from core.config import AppConfig

class Container(containers.DeclarativeContainer):
    # JWT Token Service
    app_config = providers.Singleton(AppConfig)
    jwt_config = providers.Singleton(JwtConfig)
    authorization_context = providers.Singleton(AuthorizationContext)
    jwt_token_service = providers.Singleton(JWTTokenService, jwt_config=jwt_config)
    
    vector_store = providers.Singleton(VectorStorageClientImpl)
    blob_storage = providers.Singleton(BlobStorageClientImpl)

    docling = providers.Singleton(DocumentConverter)
    docling_file_converter = providers.Singleton(DoclingConverter, docling_converter=docling)
    file_conversion_service = providers.Singleton(ConversionService, converter=docling_file_converter)

    chunker = providers.Singleton(LangChainRecursiveChunker)
    chunking_service = providers.Singleton(ChunkingService, chunker=chunker)

    embedding_model = providers.Singleton(SentenceTransformersEmbeddingModel)
    embedding_service = providers.Singleton(EmbeddingService, embedding_model=embedding_model)

    ingestion_service = providers.Singleton(
        IngestionService,
        file_conversion_service=file_conversion_service,
        chunking_service=chunking_service,
        embedding_service=embedding_service,
        vector_store=vector_store,
        blob_storage=blob_storage,
    )


def inject_dependencies() -> None:
    container = Container()
    container.wire(modules=['core.api.router'])
    container.wire(modules=['__main__'])