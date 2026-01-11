from __future__ import annotations
from core.domain.chunk import Chunk
from datetime import datetime
from pydantic import BaseModel, RootModel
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


class VectorDbChunkModel(BaseModel):
    file_id: str
    embedding: list[float]
    metadata: dict | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    # tolerate either 'chunk_text' or 'chunk' from the API
    chunk_text: str | None = None
    chunk: str | None = None

    def to_domain(self) -> Chunk:
        return Chunk(
            file_id=self.file_id,
            chunk_text=self.chunk_text or self.chunk or "",
            embedding=self.embedding,
            metadata=self.metadata,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )

class ChunkList(RootModel[list[VectorDbChunkModel]]):
    root: list[VectorDbChunkModel]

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
        

    async def get_chunks_by_embedding(self, embedding: list[float], limit:int, offset: int)-> list[Chunk]: 
        async with httpx.AsyncClient(timeout=self._vector_storage_config.timeout) as client:
            headers = self._prepare_request_heaaders()
            url = self._vector_storage_config.get_chunks_by_embedding_url
            payload = {
                "embedding": embedding,
                "limit": limit,
                "offset": offset
            }

            response: Response = await client.post(url, json=payload, headers=headers)

            if response.status_code != 200:
                logger.error("Failed to fetch chunks for vector db")
            response.raise_for_status()

            data = response.json()


            validated = ChunkList.model_validate(data).root
            return [item.to_domain() for item in validated]
