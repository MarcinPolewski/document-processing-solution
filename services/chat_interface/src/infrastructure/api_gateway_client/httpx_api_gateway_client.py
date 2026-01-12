from __future__ import annotations
from typing import TYPE_CHECKING
import httpx
from infrastructure.api_gateway_client.api_gateway_client import APIGatewayClient
from logging import getLogger 

if TYPE_CHECKING:
    from config import ApiGatewayServiceConfig

logger = getLogger(__name__)
class HttpxAPIGatewayClient(APIGatewayClient):
    def __init__(self, api_gateway_service_config: ApiGatewayServiceConfig):
        self._config = api_gateway_service_config
        self._transport = httpx.AsyncHTTPTransport(retries=3)

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}

    async def login(self, email: str, password: str) -> str:
        """Authenticate the user and return a token."""
        async with httpx.AsyncClient(transport=self._transport, cookies={}) as client:
            logger.info(f"Requesting CSRF token from {self._config.csrf_token_url}")
            csrf_response = await client.get(self._config.csrf_token_url)
            csrf_response.raise_for_status()
            csrf_token = csrf_response.cookies.get("csrf_token", "")

            headers = {"X-CSRF-Token": csrf_token}

            logger.info(f"sending login request in user {email} at {self._config.login_url}")
            login_response = await client.post(
                self._config.login_url,
                json={"email": email, "password": password},
                headers=headers,
            )
            logger.info(f"received login response: {login_response.status_code} {login_response.text}")
            login_response.raise_for_status()
            response_data = login_response.json()
            return response_data["token"]


    async def register(self, email: str, password: str, username: str) -> str:
        """Register a new user and return a token."""
        async with httpx.AsyncClient(transport=self._transport, cookies={}) as client:
            csrf_response = await client.get(self._config.csrf_token_url)
            csrf_response.raise_for_status()
            csrf_token = csrf_response.cookies.get("csrf_token", "")

            headers = {"X-CSRF-Token": csrf_token}

            register_response = await client.post(
                self._config.register_url,
                json={"email": email, "password": password, "username": username},
                headers=headers,
            )
            register_response.raise_for_status()
            response_data = register_response.json()
            return response_data["token"]


    async def find_chunks(self, token:str, related_text: str, top_k: int = 5) -> list:
        """Find relevant text chunks based on the related text."""
        async with httpx.AsyncClient(transport=self._transport, cookies={}) as client:
            csrf_response = await client.get(self._config.csrf_token_url)
            csrf_response.raise_for_status()
            csrf_token = csrf_response.cookies.get("csrf_token", "")

            headers = {"Authorization": f"Bearer {token}", "X-CSRF-Token": csrf_token}

            find_chunks_response = await client.post(
                self._config.find_chunks_url,
                json={"text_query": related_text, "limit": top_k, "offset": 0},
                headers=headers,
            )
            find_chunks_response.raise_for_status()
            response_data = find_chunks_response.json()
            return response_data["chunks"]