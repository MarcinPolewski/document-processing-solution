from __future__ import annotations
from uuid import uuid4
from auth.token_creation.errors import InvalidCredentialsError
from typing import TYPE_CHECKING
from pydantic.types import SecretStr
import secrets

if TYPE_CHECKING:
    from pydantic.networks import EmailStr
    from argon2 import PasswordHasher
    from auth.token_creation.domain.user import User
    from auth.token_creation.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWork
    from auth.token_creation.infrastructure.uow.sql_alchemy_uow import SqlAlchemyUnitOfWorkFactory
    from auth.token_creation.infrastructure.repositories.user_repository import UserRepository
    from auth.token_creation.service_layer.jwt_token_service import JwtCreationService

class AuthenticationService:
    def __init__(self,
        unit_of_work_factory: SqlAlchemyUnitOfWorkFactory,
        jwt_service: JwtCreationService,
        password_hasher: PasswordHasher,
    ):
        self._unit_of_work_factory = unit_of_work_factory
        self._jwt_service = jwt_service
        self._password_hasher = password_hasher

    async def _hash_password(self, password: SecretStr) -> SecretStr: 
        hashed = self._password_hasher.hash(password.get_secret_value())
        return SecretStr(secret_value=hashed)

    def _do_passwords_match(self, hashed_password: SecretStr, plain_password:  SecretStr) -> bool:
        try:
            return self._password_hasher.verify(
                hashed_password.get_secret_value(),
                plain_password.get_secret_value()
            )
        except Exception:
            return False

    async def login(self, username: SecretStr, password: SecretStr) -> SecretStr:
        unit_of_work: SqlAlchemyUnitOfWork = await self._unit_of_work_factory()
        
        async with unit_of_work as uow:
            user: User | None = await uow.user_repository.get_by_email(username.get_secret_value())
            if user is None:
                raise InvalidCredentialsError("Invalid username or password")
            
            if self._do_passwords_match(
                hashed_password=user.hashed_password,
                plain_password=password
            ) is False:
                raise InvalidCredentialsError("Invalid username or password")

            return SecretStr(secret_value=self._jwt_service.create_token(user=user))


    async def register(self, username: SecretStr, email: EmailStr, password: SecretStr) -> SecretStr:
        unit_of_work: SqlAlchemyUnitOfWork = await self._unit_of_work_factory()

        async with unit_of_work as uow:
            existing_user: User | None = await uow.user_repository.get_by_email(username.get_secret_value())
            if existing_user is not None:
                raise InvalidCredentialsError("User already exists")

            hashed_password: SecretStr = await self._hash_password(password)
            new_user = User(
                id=str(uuid4()),
                username=username.get_secret_value(),
                email=email,
                hashed_password=hashed_password
            )
            await uow.user_repository.add(new_user)
            await uow.commit()

        return SecretStr(secret_value="mock_jwt_token_for_" + username.get_secret_value())
    
    async def generate_csrf_token(self) -> str:
         return secrets.token_urlsafe(64)
        
        