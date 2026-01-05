from __future__ import annotations
from typing import TYPE_CHECKING


from abc import ABC, abstractmethod
if TYPE_CHECKING:
    from uuid import UUID


class VectorStorageClient(ABC):
    @abstractmethod
    async def store_vector(self, file_id: UUID, chunk: str, embedding: list[float]) -> None:
        ...