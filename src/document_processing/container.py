from dependency_injector import containers, providers

from document_processing.service_layer.chunking_service import ChunkingService
from document_processing.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from document_processing.infrastructure.embedding_model.sentence_transformers_embedding_model import SentenceTransformersEmbeddingModel
from document_processing.service_layer.embeding_service import EmbeddingService
from document_processing.service_layer.document_processing_service import DocumentProcessingService


class Container(containers.DeclarativeContainer):
    chunker = providers.Singleton(LangChainRecursiveChunker)
    chunking_service = providers.Singleton(ChunkingService, chunker=chunker)

    embedding_model = providers.Singleton(SentenceTransformersEmbeddingModel)
    embedding_service = providers.Singleton(EmbeddingService, embedding_model=embedding_model)

    document_processing_service = providers.Singleton(
        DocumentProcessingService, embedding_service=embedding_service, chunking_service=chunking_service
    )


def inject_dependencies():
    container = Container()
    container.wire(modules=['document_processing.api.code_interface.document_processing'])
