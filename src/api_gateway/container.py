from dependency_injector import containers, providers

from api_gateway.service_layer.document_service import DocumentService
from api_gateway.infrastructure.document_ingestion_orchestrator_code_interfacce import DocumentIngestionOrchestratorCodeInterface


class Container(containers.DeclarativeContainer):
    document_ingestion_orchestrator = providers.Singleton(DocumentIngestionOrchestratorCodeInterface)
    document_service = providers.Singleton(
        DocumentService, document_ingestion_orchestrator=document_ingestion_orchestrator
    )


def inject_dependencies():
    container = Container()
    container.wire(modules=['api_gateway.api.controllers.documents'])
