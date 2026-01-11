from __future__ import annotations
from core.infrastructure.vector_storage_client.vector_storage_client import VectorStorageClient
from typing import TYPE_CHECKING
from logging import getLogger 
import httpx

if TYPE_CHECKING:
    from httpx import Response

    from uuid import UUID
    from auth.authorization_context import AuthorizationContext
    from core.config import VectorStorageConfig

logger = getLogger(__name__)

class VectorStorageClientImpl(VectorStorageClient):

    def __init__(self, vector_storage_client_config: VectorStorageConfig, authorization_context: AuthorizationContext)->None: 
        self._vector_storage_config = vector_storage_client_config
        self._authorization_context = authorization_context

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}
    
    async def store_vector(self, file_id: UUID, chunk: str, embedding: list[float]) -> None:
        async with httpx.AsyncClient(timeout=self._vector_storage_config.timeout) as client:
            headers = self._prepare_request_heaaders()
            url = self._vector_storage_config.upload_url
            payload = {
                "file_id": str(file_id),
                "chunk": chunk,
                "embedding": embedding
            }
            response: Response = await client.post(url, json=payload, headers=headers)
            if response.status_code != 200:
                logger.error(f"Failed to store vector for file_id {file_id}. Status code: {response.status_code}, Response: {response.text} details. ")
            response.raise_for_status()
        
