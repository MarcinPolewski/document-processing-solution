from document_ingestion_orchestrator.domain.vector_storage_service import VectorStore
from io import BytesIO


class VectorStoreCodeInterface(VectorStore):
    def store_embedding(self, document_id: str, embedding: list[float], text: str) -> None: ...
