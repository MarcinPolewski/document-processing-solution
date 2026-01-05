class AuthorizationError(Exception):
    """Base class for authentication-related exceptions."""
    ...

class InvalidCredentialsError(AuthorizationError):
    """Custom exception for invalid credentials."""
    ...

class UserAlreadyExistsError(AuthorizationError):
    """Custom exception for user already exists scenario."""
    ...

class MissingJwtTokenError(AuthorizationError):
    pass

class MissingAuthenticatedUserError(AuthorizationError):
    pass