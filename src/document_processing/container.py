from dependency_injector import containers, providers 

from document_processing.service_layer.chunking_service import ChunkingService
from document_processing.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from document_processing.infrastructure.embedding_model.sentence_transformers_embedding_model import EmbeddingModel
from document_processing.service_layer.embeding_service import EmbeddingService
from document_processing.service_layer.document_processing_service import DocumentProcessingService

class Container(containers.DeclarativeContainer):
    chunker = providers.Singleton(LangChainRecursiveChunker)
    chunking_service = providers.Singleton(ChunkingService, chunker=chunker)

    embedding_model = providers.Singleton(EmbeddingModel)
    embedding_service = providers.Singleton(
        EmbeddingService,
        embedding_model=embedding_model
    )

    documnet_processing_service = providers.Singleton(
        DocumentProcessingService,
        embedding_service=embedding_service,
        chunking_service=chunking_service
    )


def inject_dependencies():
    container = Container()
    container.wire(modules=["document_chunking.api.controller.chunking"])
    return container