class AuthorizationError(Exception):
    pass

class MissingJwtTokenError(AuthorizationError):
    pass

class MissingAuthenticatedUserError(AuthorizationError):
    pass