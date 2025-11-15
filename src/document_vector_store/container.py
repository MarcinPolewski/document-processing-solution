from dependency_injector.containers import DeclarativeContainer
from dependency_injector import providers
from document_vector_store.service_layer.document_service import DocumentStorageServiceLayer


class Container(DeclarativeContainer):
    vector_store_service = providers.Singleton(DocumentStorageServiceLayer)


def inject_dependencies():
    container = Container()
    # container.wire(modules=["src.api_gateway.api.controllers.documents"])
