from src.document_processing.service_layer.embeding_service import EmbeddingService
from src.document_processing.service_layer.chunking_service import ChunkingService


class DocumentProcessingService:
    def __init__(self, embedding_service: EmbeddingService, chunking_service: ChunkingService) -> None:
        self._embedding_service = embedding_service
        self._chunking_service = chunking_service

    def process_document(self, document: str):
        chunks = self._chunking_service.chunk_document(document)
        embeddings = self._embedding_service.generate_embeddings_for_chunks(chunks)
        chunks_with_embeddings = list(zip(chunks, embeddings))
        return chunks_with_embeddings
