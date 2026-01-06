from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import select, func

from datetime import datetime, timezone
if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession
    from core.domain.chunk import Chunk

class ChunkRepositoryFactory:
    def __call__(self, async_session: AsyncSession)->ChunkRepository:
        return ChunkRepository(async_session)


class ChunkRepository:
    def __init__(self, async_session: AsyncSession):
        self._session = async_session
    
    async def add(self, chunk: Chunk) -> None:
        chunk.created_at = datetime.now(tz=timezone.utc)
        chunk.updated_at = datetime.now(tz=timezone.utc)
        self._session.add(chunk)

    # async def update(self, chunk: Chunk) -> Chunk:
    #     chunk.updated_at = datetime.now(tz=timezone.utc)
    #     await self._session.merge(chunk)
    #     await self._session.flush()
    #     await self._session.refresh(chunk)
    #     return chunk

    async def find_by_embedding(self, embedding: list[float], top_k: int) -> list[Chunk]:
        stmt = (
            select(Chunk)
            .order_by(func.cosine_distance(Chunk.embedding, embedding))
            .limit(top_k)
        )
        result = await self._session.execute(stmt)
        chunks = list(result.scalars().all())
        return chunks