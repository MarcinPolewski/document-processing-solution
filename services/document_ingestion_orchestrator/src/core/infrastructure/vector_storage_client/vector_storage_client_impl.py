from __future__ import annotations
from core.infrastructure.vector_storage_client.vector_storage_client import VectorStorageClient
from typing import TYPE_CHECKING
from logging import getLogger 

if TYPE_CHECKING:
    from uuid import UUID

logger = getLogger(__name__)

class VectorStorageClientImpl(VectorStorageClient):
    async def store_vector(self, file_id: UUID, chunk: str, embedding: list[float]) -> None:
        logger.info(f"Storing vector for\nfile ID: {file_id}\n chunk: {chunk}\n embedding: {embedding[:10]}...")
