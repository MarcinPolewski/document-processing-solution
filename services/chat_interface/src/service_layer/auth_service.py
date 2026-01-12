from infrastructure.api_gateway_client.api_gateway_client import APIGatewayClient


class AuthService: 
    def __init__(self, api_gateway_client: APIGatewayClient):
        self._api_gateway_client = api_gateway_client

    async def login(self, username: str, password: str) -> str:
        """Login user and return authentication token."""

        return await self._api_gateway_client.login(username, password)