from domain.document_ingestion_orchestrator import DocumentIngestionOrchestrator
from io import BytesIO


class DocumentIngestionOrchestratorCodeInterface(DocumentIngestionOrchestrator):
    def ingest_document(self, document: BytesIO) -> None:
        print("ingestion started..")
