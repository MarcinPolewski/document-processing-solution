
from __future__ import annotations
from typing import TYPE_CHECKING

from typing import Callable
from core.infrastructure.repositories.sql_alchemy_chunk_repository import ChunkRepository

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio.session import AsyncSession

class SqlAlchemyUnitOfWork: 
    def __init__(self, session: AsyncSession, chunk_repository: ChunkRepository) -> None:
        self._session = session
        self.chunks = chunk_repository

    async def commit(self) -> None:
        await self._session.commit()

    async def rollback(self) -> None:
        await self._session.rollback()


    async def __aenter__(self) -> SqlAlchemyUnitOfWork:
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        try:
            if exc_type:
                await self._session.rollback()
            else:
                await self._session.commit()
        finally:
            await self._session.close()

class SqlAlchemyUnitOfWorkFactory:
    
    def __init__(
        self,
        session_factory: Callable[[], AsyncSession],
        chunk_repository_factory: Callable[[AsyncSession], ChunkRepository],
    ):
        self._session_factory = session_factory
        self._chunk_repository_factory = chunk_repository_factory

    async def __call__(self) -> SqlAlchemyUnitOfWork:
        session = self._session_factory()
        chunk_repo = self._chunk_repository_factory(session)
    
        return SqlAlchemyUnitOfWork(
            session=session,
            chunk_repository=chunk_repo,
        ) 

