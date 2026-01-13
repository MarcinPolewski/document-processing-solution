from httpx import AsyncClient
import pytest
from test_utils import get_csrf_token, register_user, login_user, get_user_id_from_token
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
async def test_auth_flow(base_url: str, unique_user: dict[str: str]):
    email = unique_user["email"]
    password = unique_user["password"]
    username = unique_user["username"]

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
async def test_missing_csrf_token(base_url: str, unique_user: dict[str: str]):
    email = unique_user["email"]
    password = unique_user["password"]
    username = unique_user["username"]

    # ======= registration =======
    register_request = RegisterRequest(
        username=username,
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


@pytest.mark.asyncio
async def test_register_and_login_success(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)

        await register_user(
            ac,
            unique_user["username"],
            unique_user["email"],
            unique_user["password"],
            csrf_token,
        )

        login_resp = await login_user(
            ac,
            unique_user["email"],
            unique_user["password"],
            csrf_token,
        )

        assert "token" in login_resp
        user_id = get_user_id_from_token(login_resp["token"])
        assert user_id is not None


@pytest.mark.asyncio
async def test_register_without_csrf(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url) as ac:
        resp = await ac.post(
            "/auth/register",
            json={
                "username": unique_user["username"],
                "email": unique_user["email"],
                "password": unique_user["password"],
            },
        )

        assert resp.status_code == 403


@pytest.mark.asyncio
async def test_login_without_csrf(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)
        await register_user(
            ac,
            unique_user["username"],
            unique_user["email"],
            unique_user["password"],
            csrf_token,
        )

    async with AsyncClient(base_url=base_url) as ac:
        resp = await ac.post(
            "/auth/login",
            json={
                "email": unique_user["email"],
                "password": unique_user["password"],
            },
        )

        assert resp.status_code == 403


@pytest.mark.asyncio
async def test_login_wrong_password(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)
        await register_user(
            ac,
            unique_user["username"],
            unique_user["email"],
            unique_user["password"],
            csrf_token,
        )

        resp = await ac.post(
            "/auth/login",
            json={
                "email": unique_user["email"],
                "password": "WrongPassword123!",
            },
            headers={"X-CSRF-Token": csrf_token},
        )

        assert resp.status_code == 401


@pytest.mark.asyncio
async def test_login_non_existing_user(base_url: str):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)

        resp = await ac.post(
            "/auth/login",
            json={
                "email": "ghost@example.com",
                "password": "DoesNotExist123!",
            },
            headers={"X-CSRF-Token": csrf_token},
        )

        assert resp.status_code == 401


@pytest.mark.asyncio
async def test_register_invalid_email(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)

        resp = await ac.post(
            "/auth/register",
            json={
                "username": unique_user["username"],
                "email": "not-an-email",
                "password": unique_user["password"],
            },
            headers={"X-CSRF-Token": csrf_token},
        )

        assert resp.status_code == 422


@pytest.mark.asyncio
async def test_tokens_are_unique_per_user(
    base_url: str,
    unique_user: dict[str, str],
    another_unique_user: dict[str, str],
):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf = await get_csrf_token(ac)

        await register_user(ac, **unique_user, csrf_token=csrf)
        token_a = (await login_user(ac, unique_user["email"], unique_user["password"], csrf))["token"]

        await register_user(ac, **another_unique_user, csrf_token=csrf)
        token_b = (await login_user(ac, another_unique_user["email"], another_unique_user["password"], csrf))["token"]

        assert token_a != token_b

