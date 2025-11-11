import pytest
from src.document_processing.domain.chunker import Chunker
from src.document_processing.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from src.document_processing.service_layer.chunking_service import ChunkingService


@pytest.fixture
def chunker() -> Chunker:
    return LangChainRecursiveChunker()


@pytest.fixture
def chunking_service(chunker: Chunker) -> ChunkingService:
    return ChunkingService(chunker=chunker)


@pytest.fixture
def embedding_model():
    from src.document_processing.infrastructure.embedding_model.sentence_transformers_embedding_model import (
        SentenceTransformersEmbeddingModel,
    )

    return SentenceTransformersEmbeddingModel('test')


@pytest.fixture
def embedding_service(embedding_model):
    from src.document_processing.service_layer.embeding_service import EmbeddingService

    return EmbeddingService(embedding_model=embedding_model)
