from __future__ import annotations
from auth.token_creation.infrastructure.repositories.user_repository import UserRepository
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio.session import AsyncSession
    from typing import Callable

class SqlAlchemyUnitOfWork:
    def __init__(
        self,
        session: AsyncSession,
        user_repository: UserRepository,
    ):
        self._session = session
        self.user_repository = user_repository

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
        user_repository_factory: Callable[[AsyncSession], UserRepository],
    ):
        self._session_factory = session_factory
        self._user_repository_factory = user_repository_factory

    async def __call__(self) -> SqlAlchemyUnitOfWork:
        session = self._session_factory()
        user_repo = self._user_repository_factory(session)
    
        return SqlAlchemyUnitOfWork(
            session=session,
            user_repository=user_repo,
        ) 







