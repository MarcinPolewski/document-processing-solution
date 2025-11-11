from dependency_injector import containers, providers
from document_ingestion_orchestrator.service_layer.ingestion_service import IngestionService
from document_ingestion_orchestrator.infrastructure.blob_storage_code_interface import BlobStorageCodeInterface
from document_ingestion_orchestrator.infrastructure.file_converter_code_interface import FileConverterCodeInterface
from document_ingestion_orchestrator.infrastructure.document_processor_code_interface import DocumentProcessorCodeInterface
from document_ingestion_orchestrator.infrastructure.vector_storage_code_interface import VectorStoreCodeInterface


class Container(containers.DeclarativeContainer):
    file_converter = providers.Singleton(FileConverterCodeInterface)
    document_processor = providers.Singleton(DocumentProcessorCodeInterface)
    vector_store = providers.Singleton(VectorStoreCodeInterface)
    blob_storage = providers.Singleton(BlobStorageCodeInterface)

    document_ingestion_orchestrator = providers.Singleton(
        IngestionService,
        file_converter=file_converter,
        document_processor=document_processor,
        vector_store=vector_store,
        blob_storage=blob_storage
    )


def inject_dependencies():
    container = Container()
    container.wire(modules=['document_ingestion_orchestrator.api.code_interface.document_ingestion'])
