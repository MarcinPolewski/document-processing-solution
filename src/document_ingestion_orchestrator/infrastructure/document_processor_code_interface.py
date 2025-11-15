from document_processing.api.code_interface.document_processing import process_document
from document_ingestion_orchestrator.domain.document_processor import DocumentProcessor


class DocumentProcessorCodeInterface(DocumentProcessor):
    def process_document(self, document_in_markdown: str) -> dict:
        print('Processing document')
        return process_document(document_in_markdown)
