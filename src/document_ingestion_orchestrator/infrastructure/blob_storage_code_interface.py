from document_ingestion_orchestrator.domain.blob_storage import BlobStorage
from io import BytesIO

class BlobStorageCodeInterface(BlobStorage):

    def save_document(document_id, file: BytesIO) -> None:
        print("Saving document to blob storage")

    def retrieve_document(document_id) -> BytesIO:
        print("Retrieving document from blob storage")
        return BytesIO()  
