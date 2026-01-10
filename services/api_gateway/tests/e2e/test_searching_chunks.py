from httpx import AsyncClient
import pytest
import io
from pathlib import Path

from uuid import uuid4
from pydantic import BaseModel
from pydantic.networks import EmailStr
class LoginRequest(BaseModel):
    email: EmailStr
    password: str 

class RegisterRequest(BaseModel):
    username: str 
    password: str
    email: EmailStr

class FindChunksRequest(BaseModel):
    text_query: str 
    limit: int 
    offset: int

class AddFileRequest(BaseModel):
    file_name: str

@pytest.mark.asyncio
async def test_searching_for_chunks(base_url: str):
    email = f"test_{uuid4().hex}@email.com"
    username = f"user_{uuid4().hex}"
    password = "securepassword"

    csrf_token = None

    async with AsyncClient(base_url=base_url, cookies={}) as ac:
        # ======= csrf token retrieval =======

        response = await ac.get("/auth/csrf-token")
        csrf_token = response.cookies.get("csrf_token")

        headers = {"X-CSRF-Token": csrf_token}

        # ======= registration =======
        register_request = RegisterRequest(
            username=username,
            email=email,
            password=password
        ) 

        response = await ac.post("/auth/register", json=register_request.dict(), headers=headers)
        register_response = response.json()

        # ======= login =======
        login_request = LoginRequest(
            email=email,
            password=password
        ) 

        response = await ac.post("/auth/login", json=login_request.dict(), headers=headers)
        login_response = response.json()
        auth_token = login_response["token"]

        # # ======= file upload =======
        
        # # Read the test PDF file from the same directory
        # test_file_path = Path(__file__).parent / "test_upload_file.pdf"
        
        # with open(test_file_path, "rb") as test_file:
        #     test_file_content = test_file.read()

        # # Set up headers with authentication
        # file_upload_headers = {
        #     "X-CSRF-Token": csrf_token,
        #     "Authorization": f"Bearer {auth_token}"
        # }

        # # Prepare the multipart form data
        # files = {
        #     'file': ('test_upload_file.pdf', test_file_content, 'application/pdf')
        # }
        
        # response = await ac.post("/files/", files=files, headers=file_upload_headers)

        # ======= retrieval of chunks ======

        file_upload_headers = {
            "X-CSRF-Token": csrf_token,
            "Authorization": f"Bearer {auth_token}"
        }

        find_request = FindChunksRequest(
            text_query="Mateusz Wawrzyniak",
            limit=2,
            offset=0,
        )

        response = await ac.post("/files/find-chunks/", headers=file_upload_headers, json=find_request.model_dump())

        # ======= assertions =======
        assert response.status_code == 200

        response_data = response.json()
        print("=====\n")
        print(response_data["chunks"])
        print("\n=====")
