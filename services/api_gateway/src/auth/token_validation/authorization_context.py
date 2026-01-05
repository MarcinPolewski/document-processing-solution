from __future__ import annotations
from auth.token_validation.errors import MissingAuthenticatedUserError
from typing import TYPE_CHECKING
from contextlib import contextmanager
from contextvars import ContextVar, Token

if TYPE_CHECKING:
    from auth.token_validation.models import AuthenticatedUser



class AuthorizationContext:
    """Thread-safe and async-aware authorization context management."""

    def __init__(self):
        self._authorized_user_context: ContextVar[AuthenticatedUser | None] = ContextVar(
            "authorized_user_context", default=None
        )

    def get_authorized_user(self) -> AuthenticatedUser:
        """Retrieve the currently authorized user from the context."""
        user = self._authorized_user_context.get(None)
        if user is None:
            raise MissingAuthenticatedUserError("No authorized user in context.")
        return user


    def set_authorized_user(self, user: AuthenticatedUser) -> Token[AuthenticatedUser | None]:
        """Set the currently authorized user in the context and return a token for cleanup."""
        return self._authorized_user_context.set(user)

    def clear_authorized_user(self) -> None:
        """Clear the currently authorized user from the context."""
        self._authorized_user_context.set(None)

    def is_authenticated(self) -> bool:
        """Check if there's an authenticated user in the current context."""
        return self._authorized_user_context.get(None) is not None


    @contextmanager
    def with_user(self, user: AuthenticatedUser):
        """Context manager for temporarily setting an authenticated user."""
        token = self.set_authorized_user(user)
        try:
            yield user
        finally:
            self._authorized_user_context.reset(token)