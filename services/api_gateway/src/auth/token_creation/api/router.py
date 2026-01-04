from pydantic.types import SecretStr
from auth.token_creation.api.models import RegisterResponse
from auth.token_creation.api.models import RegisterRequest
from auth.token_creation.api.models import LoginResponse
from auth.token_creation.api.models import LoginRequest
from fastapi.exceptions import HTTPException
from auth.token_creation.service_layer.authentication_service import AuthenticationService
from fastapi import APIRouter, Depends, Response, status
from dependency_injector.wiring import Provide, inject
from container import Container
from auth.token_creation.errors import UserAlreadyExistsError, InvalidCredentialsError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/me")
@inject
async def get_me(auth_service: AuthenticationService = Depends(Provide[Container.authentication_service])):
    return {"message": "You are logged in"}

@router.post("/login")
@inject
async def login(
    login_request: LoginRequest,
    response: Response,
    auth_service: AuthenticationService = Depends(Provide[Container.authentication_service]),
)->LoginResponse:
    # Implement login logic here
    try:
        jwt_token = await auth_service.login(login_request.username, login_request.password)
        response.set_cookie(key="session", value=jwt_token.get_secret_value(), httponly=True, secure=True, samesite="lax")
        return LoginResponse(message="Login successful")
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials") from e


@router.post("/register")
@inject
async def register(register_request: RegisterRequest, response: Response, auth_service: AuthenticationService = Depends(Provide[Container.authentication_service]),
) -> RegisterResponse:
    try:
        jwt_token = await auth_service.register(username=register_request.username, email=register_request.email, password=register_request.password)
        response.set_cookie(key="session", value=jwt_token.get_secret_value(), httponly=True, secure=True, samesite="lax")
        return RegisterResponse(message="Registration successful")
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists") from e

@router.get("/csrf-token")
@inject
async def get_csrf_token(response: Response, auth_service: AuthenticationService = Depends(Provide[Container.authentication_service]),
) -> None:
    csrf_token = await auth_service.generate_csrf_token()
    response.set_cookie(key="csrf_token", value=csrf_token, httponly=False, secure=True, samesite="strict")
