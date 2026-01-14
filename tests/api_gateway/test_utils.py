import jwt
from httpx import AsyncClient
from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str 


class RegisterRequest(BaseModel):
    username: str 
    password: str
    email: EmailStr


def get_user_id_from_token(token: str) -> str:
    payload = jwt.decode(token, options={"verify_signature": False})
    return payload.get("user_id") or payload.get("sub")


async def get_csrf_token(ac: AsyncClient) -> str:
    resp = await ac.get("/auth/csrf-token")
    resp.raise_for_status()
    token = resp.cookies.get("csrf_token")
    if not token:
        raise ValueError("Nie udało się pobrać CSRF tokena")
    return token


async def register_user(ac: AsyncClient, username: str, email: str, password: str, csrf_token: str) -> None:
    headers = {"X-CSRF-Token": csrf_token}
    register_request = RegisterRequest(
        username=username,
        email=email,
        password=password
    )
    resp = await ac.post("/auth/register", json=register_request.model_dump(), headers=headers)
    resp.raise_for_status()


async def login_user(ac: AsyncClient, email: str, password: str, csrf_token: str) -> dict:
    headers = {"X-CSRF-Token": csrf_token}
    login_request = LoginRequest(email=email, password=password)
    resp = await ac.post("/auth/login", json=login_request.model_dump(), headers=headers)
    resp.raise_for_status()
    return resp.json()
