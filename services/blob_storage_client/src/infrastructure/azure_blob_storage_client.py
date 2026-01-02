from azure.core.exceptions import ResourceNotFoundError, ResourceExistsError
from azure.storage.blob import BlobServiceClient, ContentSettings

from dotenv import load_dotenv
from typing import Optional
import os

from domain import GenericBlobStorageClient

load_dotenv()

class AzureBlobStorageClient(GenericBlobStorageClient):
    """ Client for Azure Blob Storage """

    def __init__(self):
        container_name = os.getenv("AZURE_BLOB_CONTAINER")
        if not container_name:
            raise RuntimeError("Missing Azure Blob Storage container name (check .env)")

        connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        if connection_string:
            ''' If using azurite '''
            self._service = BlobServiceClient.from_connection_string(connection_string)

        else:
            ''' If using official Azure Blob Storage'''
            account_key = os.getenv("AZURE_STORAGE_ACCOUNT_KEY")
            account_url = os.getenv("AZURE_STORAGE_URL")

            if not all([account_key, account_url]):
                raise RuntimeError("Missing Azure Blob Storage environment variables (check .env)")

            self._service = BlobServiceClient(
                account_url=account_url,
                credential=account_key,
            )

        self._container_name = container_name
        self._container = self._service.get_container_client(container_name)

        try:
            self._container.create_container()
        except ResourceExistsError:
            pass

    def upload(
        self,
        filename: str,
        file: bytes,
        overwrite: bool = True,
        content_type: Optional[str] = None
        ) -> str:
        """ Uploads a file to the Azure Blob Storage """

        if not filename or not file:
            raise ValueError("filename and file required")

        blob = self._container.get_blob_client(filename)

        blob.upload_blob(
            file,
            overwrite=overwrite,
            content_settings=ContentSettings(content_type=content_type)
            if content_type
            else None,
        )

        return blob.url

    def fetch(self, filename: str) -> bytes:
        if not filename:
            raise ValueError("filename required")

        blob = self._container.get_blob_client(filename)

        try:
            return blob.download_blob().readall()
        except ResourceNotFoundError as e:
            raise FileNotFoundError(f"Blob not found: {filename}") from e