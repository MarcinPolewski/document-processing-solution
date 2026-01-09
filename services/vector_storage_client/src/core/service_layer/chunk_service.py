from __future__ import annotations
from typing import TYPE_CHECKING
import asyncio

from core.domain.chunk import Chunk

if TYPE_CHECKING:
    from core.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWork
    from core.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWorkFactory


class ChunkService:
    def __init__(self,unit_of_work_factory: SqlAlchemyUnitOfWorkFactory,
) -> None:
        self._unit_of_work_factory = unit_of_work_factory
    
    async def add_chunk(self, file_id: str, chunk: str, embedding: list[float]) -> None:
        chunk_object = Chunk(
            file_id=file_id,
            chunk_text=chunk,
            embedding=embedding,
        )

        unit_of_work: SqlAlchemyUnitOfWork = await self._unit_of_work_factory()

        async with unit_of_work as uow:
            await uow.chunks.add(chunk_object)
        
    def add_chunk_as_background_task(self, file_id: str, chunk: str, embedding: list[float]) -> None:
        asyncio.create_task(self.add_chunk(file_id, chunk, embedding))

    async def find_chunks(self, embedding: list[float], limit: int, offset: int) -> list[Chunk]:
        unit_of_work: SqlAlchemyUnitOfWork = await self._unit_of_work_factory()

        async with unit_of_work as uow:
            result = await uow.chunks.find_by_embedding(embedding=embedding, limit=limit, offset=offset)
            return result 
