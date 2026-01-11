from __future__ import annotations
from typing import TYPE_CHECKING
import httpx
from infrastructure.api_gateway_client.api_gateway_client import APIGatewayClient
if TYPE_CHECKING:
    from config import ApiGatewayServiceConfig

class HttpxAPIGatewayClient(APIGatewayClient):
    def __init__(self, api_gateway_service_config: ApiGatewayServiceConfig):
        self._config = api_gateway_service_config
        self._transport = httpx.AsyncHTTPTransport(retries=3)

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}

    async def login(self, email: str, password: str) -> str:
        """Authenticate the user and return a token."""
        async with httpx.AsyncClient(transport=self._transport) as client:
            csrf_response = await client.get(self._config.csrf_token_url)
            csrf_response.raise_for_status()
            csrf_token = csrf_response.cookies.get("csrftoken", "")

            headers = {"X-CSRFToken": csrf_token}

            login_response = await client.post(
                self._config.login_url,
                json={"email": email, "password": password},
                headers=headers,
            )
            login_response.raise_for_status()
            response_data = login_response.json()
            return response_data["token"]


    async def register(self, email: str, password: str, username: str) -> str:
        """Register a new user and return a token."""
        ...

    async def find_chunks(self, token, related_text: str, top_k: int = 5) -> list:
        """Find relevant text chunks based on the related text."""
        ...