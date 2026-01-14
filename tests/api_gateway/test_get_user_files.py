import pytest
from pathlib import Path
from httpx import AsyncClient
import asyncio
from test_utils import get_csrf_token, register_user, login_user, get_user_id_from_token


@pytest.mark.asyncio
async def test_upload_and_get_user_files(base_url: str, unique_user: dict[str, str]):
    email = unique_user["email"]
    password = unique_user["password"]
    username = unique_user["username"]

    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)

        await register_user(ac, username, email, password, csrf_token)

        login_response = await login_user(ac, email, password, csrf_token)
        token = login_response["token"]

        headers = {"X-CSRF-Token": csrf_token, "Authorization": f"Bearer {token}"}

        test_file_path = Path(__file__).parent / "test_upload_file.pdf"
        with open(test_file_path, "rb") as f:
            files = {'file': ('test_upload_file.pdf', f, 'application/pdf')}
            upload_resp = await ac.post("/files/", files=files, headers=headers)
            assert upload_resp.status_code == 200
            file_id = upload_resp.json()["file_id"]
            assert file_id is not None

        await asyncio.sleep(1)
        user_id = get_user_id_from_token(token)
        get_resp = await ac.get(f"/files/{user_id}", headers=headers)
        assert get_resp.status_code == 200
        files_list = get_resp.json()
        assert any(f["original_filename"] == 'test_upload_file.pdf' for f in files_list)


@pytest.mark.asyncio
async def test_get_user_files_unauthorized(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url) as ac:
        user_id = "some-user-id"
        resp = await ac.get(f"/files/{user_id}")
        assert resp.status_code == 403


@pytest.mark.asyncio
async def test_get_user_files_empty_list(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)
        await register_user(ac, unique_user["username"], unique_user["email"], unique_user["password"], csrf_token)
        login_resp = await login_user(ac, unique_user["email"], unique_user["password"], csrf_token)
        token = login_resp["token"]

        user_id = get_user_id_from_token(token)
        headers = {"Authorization": f"Bearer {token}", "X-CSRF-Token": csrf_token}

        resp = await ac.get(f"/files/{user_id}", headers=headers)
        assert resp.status_code == 200
        assert resp.json() == []


@pytest.mark.asyncio
async def test_upload_file_without_csrf(base_url: str, unique_user: dict[str, str]):
    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        csrf_token = await get_csrf_token(ac)
        await register_user(ac, unique_user["username"], unique_user["email"], unique_user["password"], csrf_token)
        login_resp = await login_user(ac, unique_user["email"], unique_user["password"], csrf_token)
        token = login_resp["token"]

        headers = {"Authorization": f"Bearer {token}"}

        path = Path(__file__).parent / "test_upload_file.pdf"
        with open(path, "rb") as f:
            files = {"file": ("file.pdf", f, "application/pdf")}
            resp = await ac.post("/files/", files=files, headers=headers)

        assert resp.status_code == 403
