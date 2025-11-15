from document_ingestion_orchestrator.domain.blob_storage import BlobStorage
from io import BytesIO


class BlobStorageCodeInterface(BlobStorage):
    def save_file(self, document_id: str, file: BytesIO) -> None:
        print('Saving file to blob storage')

    def retrieve_file(self, document_id: str) -> BytesIO:
        print('Retrieving file from blob storage')
        return BytesIO()
