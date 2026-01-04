from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import select
from auth.token_creation.infrastructure.database.sql_alchemy_database import users_table
from auth.token_creation.domain.user import User
from datetime import datetime, timezone
if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

class UserRepositoryFactory: 
    def __call__(cls, session: AsyncSession) -> UserRepository:
        return UserRepository(session=session)

class UserRepository:
    def __init__(self, session: AsyncSession):
        self._session = session
    
    async def add(self, user: User) -> None:
        user.created_at = datetime.now(tz=timezone.utc)
        user.updated_at = datetime.now(tz=timezone.utc)
        self._session.add(user)

    async def update(self, user: User) -> User:
        user.updated_at = datetime.now(tz=timezone.utc)
        await self._session.merge(user)
        await self._session.flush()
        await self._session.refresh(user)
        return user

    async def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(users_table.c.email == email)
        result = await self._session.execute(stmt)
        return result.scalars().first()

    async def get_by_id(self, id: str) -> User | None:
        stmt = select(User).where(users_table.c.id == id)
        result = await self._session.execute(stmt)
        return result.scalars().first()