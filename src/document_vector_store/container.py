from dependency_injector.containers import DeclarativeContainer
from dependency_injector import providers
from document_vector_store.service_layer.document_service import DocumentStorageServiceLayer


class Container(DeclarativeContainer):
    vector_store_service = providers.Singleton(DocumentStorageServiceLayer)
