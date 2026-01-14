from __future__ import annotations
import httpx
from logging import getLogger
from core.infrastructure.file_metadata_client.file_metadata_client import FileMetadataClient
from core.config import FileMetadataServiceConfig
from auth.token_validation.authorization_context import AuthorizationContext


logger = getLogger(__name__)


class HttpFileMetadataClient(FileMetadataClient):
    def __init__(self, file_metadata_service_config: FileMetadataServiceConfig, authorization_context: AuthorizationContext):
        self._config = file_metadata_service_config
        self._authorization_context = authorization_context
        self._transport = httpx.AsyncHTTPTransport(retries=3)

    def _prepare_request_headers(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}

    async def get_user_files(self, user_id: str):
        url = f"{self._config.service_url}/files/{user_id}"
        headers = self._prepare_request_headers()

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
