from dependency_injector.wiring import inject, Provide
from document_vector_store.service_layer.document_service import DocumentStorageServiceLayer
from document_vector_store.container import Container


@inject
def store_embedding(
    document_id: str,
    embedding: list[float],
    text: str,
    vector_store_service: DocumentStorageServiceLayer = Provide[Container.vector_store_service],
) -> None:
    vector_store_service.store_embedding({'document_id': document_id, 'embedding': embedding, 'text': text})


@inject
def search(
    query_embedding: list[float],
    top_k: int,
    vector_store_service: DocumentStorageServiceLayer = Provide[Container.vector_store_service],
) -> list:
    return vector_store_service.search(query_embedding=query_embedding, top_k=top_k)
