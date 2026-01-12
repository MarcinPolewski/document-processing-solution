from httpx import AsyncClient
import pytest
from pydantic import BaseModel, EmailStr
from uuid import uuid4

class LoginRequest(BaseModel):
    email: EmailStr
    password: str 

class RegisterRequest(BaseModel):
    username: str 
    password: str
    email: EmailStr

@pytest.mark.asyncio
async def test_auth_flow(base_url: str):
    email = f"test_{uuid4().hex}@email.com"
    username = f"user_{uuid4().hex}"
    password = "securepassword"

    csrf_token = None

    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        # ======= csrf token retrieval =======

        response = await ac.get("/auth/csrf-token")
        assert response.status_code == 200
        csrf_token = response.cookies.get("csrf_token")
        assert csrf_token is not None

        headers = {"X-CSRF-Token": csrf_token}

        # ======= registration =======
        register_request = RegisterRequest(
            username=username,
            email=email,
            password=password
        ) 

        response = await ac.post("/auth/register", json=register_request.dict(), headers=headers)
        assert response.status_code == 200
        register_response = response.json()
        assert "token" in register_response

        # ======= login =======
        login_request = LoginRequest(
            email=email,
            password=password
        ) 

        response = await ac.post("/auth/login", json=login_request.dict(), headers=headers)
        assert response.status_code == 200
        login_response = response.json()
        assert "token" in login_response


@pytest.mark.asyncio
async def test_missing_csrf_token(base_url: str):
    email = "test@email.com"
    password = "securepassword"

    # ======= registration =======
    register_request = RegisterRequest(
        username="testuser",
        email=email,
        password=password
    ) 

    async with AsyncClient(base_url=base_url) as ac:
        response = await ac.post("/auth/register", json=register_request.dict())
        assert response.status_code == 403

    # ======= login =======
    login_request = LoginRequest(
        email=email,
        password=password
    ) 

    async with AsyncClient(base_url=base_url) as ac:
        response = await ac.post("/auth/login", json=login_request.dict())
        assert response.status_code == 403
