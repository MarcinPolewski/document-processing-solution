from __future__ import annotations
from typing import TYPE_CHECKING
from core.infrastructure.blob_storage_client.blob_storage_client import BlobStorageClient
import httpx 

if TYPE_CHECKING:
    from auth.authorization_context import AuthorizationContext
    from uuid import UUID
    from io import BytesIO
    from core.config import BlobStorageConfig

from logging import getLogger

logger = getLogger(__name__)

class BlobStorageClientImpl(BlobStorageClient):

    def __init__(self, blob_storage_client: BlobStorageConfig, authorization_context: AuthorizationContext)->None: 
        self._blob_storage_config = blob_storage_client
        self._authorization_context = authorization_context

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()

        return {"Authorization": f"Bearer {authorized_user.raw_token}"}

    async def upload_file(self, file_id: UUID, file_name: str, file: BytesIO) -> None:
        async with httpx.AsyncClient(timeout=self._blob_storage_config.timeout) as client:
            headers = self._prepare_request_heaaders()
            url = self._blob_storage_config.upload_url
            files = {'file': (file_name, file)}
            response = await client.post(url, files=files, headers=headers)
            response.raise_for_status()

        logger.info(f"Uploading file {file_name} with ID {file_id} to blob storage.")
        
