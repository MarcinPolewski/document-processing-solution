from api_gateway.domain.document_ingestion_orchestrator import DocumentIngestionOrchestrator
from io import BytesIO
from document_ingestion_orchestrator.api.code_interface.document_ingestion import ingest_document


class DocumentIngestionOrchestratorCodeInterface(DocumentIngestionOrchestrator):
    def ingest_document(self, document: BytesIO) -> None:
        ingest_document(document)
