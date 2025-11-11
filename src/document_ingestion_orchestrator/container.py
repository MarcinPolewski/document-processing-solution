from dependency_injector import containers, providers
from document_ingestion_orchestrator.service_layer.ingestion_service import IngestionService


class Container(containers.DeclarativeContainer):
    document_ingestion_orchestrator = providers.Singleton(IngestionService)


def inject_dependencies():
    container = Container()
    container.wire(modules=['document_ingestion_orchestrator.api.code_interface.document_ingestion'])
