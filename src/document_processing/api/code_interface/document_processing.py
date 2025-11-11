from dependency_injector.wiring import injected, Provide
from src.document_processing.service_layer.document_processing_service import DocumentProcessingService
from document_processing.container import Container


@injected
def process_document(
    document: str, processing_service: DocumentProcessingService = Provide[Container.document_processing_service]
):
    return processing_service.process_document(document)
