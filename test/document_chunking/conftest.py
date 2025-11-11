import pytest
from src.document_chunking.domain.chunker import Chunker
from src.document_chunking.infrastructure.chunker.langchain_recursive_chunker import LangChainRecursiveChunker
from src.document_chunking.service_layer.chunking_service import ChunkingService

@pytest.fixture
def chunker() -> Chunker:
    return LangChainRecursiveChunker()

@pytest.fixture
def chunking_service(chunker: Chunker) -> ChunkingService:
    return ChunkingService(chunker=chunker)