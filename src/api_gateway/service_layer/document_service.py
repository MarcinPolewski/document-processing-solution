from io import BytesIO
from api_gateway.domain.document_ingestion_orchestrator import DocumentIngestionOrchestrator


class DocumentService:
    def __init__(self, document_ingestion_orchestrator: DocumentIngestionOrchestrator):
        self.document_ingestion_orchestrator = document_ingestion_orchestrator

    def ingest_document(self, document: BytesIO) -> None:
        self.document_ingestion_orchestrator.ingest_document(document)
