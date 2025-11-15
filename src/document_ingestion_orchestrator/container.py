from dependency_injector import containers, providers
from document_ingestion_orchestrator.service_layer.ingestion_service import IngestionService
from document_ingestion_orchestrator.infrastructure.blob_storage_code_interface import BlobStorageCodeInterface
from document_ingestion_orchestrator.infrastructure.vector_storage_code_interface import VectorStoreCodeInterface
from document_ingestion_orchestrator.service_layer.conversion_service import ConversionService
from docling.document_converter import DocumentConverter
from document_ingestion_orchestrator.infrastructure.converter.docling_converter import DoclingConverter

from document_ingestion_orchestrator.service_layer.chunking_service import ChunkingService
from document_ingestion_orchestrator.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from document_ingestion_orchestrator.infrastructure.embedding_model.sentence_transformers_embedding_model import (
    SentenceTransformersEmbeddingModel,
)
from document_ingestion_orchestrator.service_layer.embeding_service import EmbeddingService


class Container(containers.DeclarativeContainer):
    vector_store = providers.Singleton(VectorStoreCodeInterface)
    blob_storage = providers.Singleton(BlobStorageCodeInterface)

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
    container.wire(modules=['document_ingestion_orchestrator.api.code_interface.document_ingestion'])
