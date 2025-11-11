from io import BytesIO
from dependency_injector.wiring import inject, Provide
from document_ingestion_orchestrator.service_layer.ingestion_service import IngestionService
from document_ingestion_orchestrator.container import Container


@inject
def ingest_document(
    file: BytesIO,
    service: IngestionService = Provide[Container.document_ingestion_orchestrator],
) -> None:
    return service.ingest_document(file)
