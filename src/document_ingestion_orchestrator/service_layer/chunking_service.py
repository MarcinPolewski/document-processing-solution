from document_ingestion_orchestrator.domain.chunker import Chunker


class ChunkingService:
    def __init__(self, chunker: Chunker) -> None:
        self._chunker = chunker

    def chunk_document(self, document: str) -> list[str]:
        return self._chunker.chunk(document)
