from __future__ import annotations
from core.errors import IngestionError
from core.errors import IngestionServiceUnavailableError
from typing import TYPE_CHECKING

from auth.token_validation.authorization_context import AuthorizationContext
from core.infrastructure.file_ingestion_client.file_ingestion_client import FileIngestionClient
import httpx
from logging import getLogger

if TYPE_CHECKING:
    from core.config import DocumentIngestionServiceConfig
    from auth.token_validation.authorization_context import AuthorizationContext

logger = getLogger(__name__)

class HttpFileIngestionClient(FileIngestionClient):
    def __init__(self, document_ingestion_service_config: DocumentIngestionServiceConfig, authorization_context: AuthorizationContext):
        self._config = document_ingestion_service_config
        self._authorization_context = authorization_context
        self._transport = httpx.AsyncHTTPTransport(retries=3)

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}

    async def ingest_file(self, file, file_name) -> str:
        url = self._config.service_url
        headers = self._prepare_request_heaaders()
        files = {'file': (file_name, file)}
        try:
            async with httpx.AsyncClient(transport=self._transport) as client:
                response = await client.post(url, headers=headers, files=files)
                response.raise_for_status()
                response_data = response.json()
                return response_data["file_id"]
        except httpx.HTTPStatusError as e:
            logger.error("Error response from Document Ingestion Service: %s - %s", e.response.status_code, e.response.text)
            raise IngestionError("Failed to ingest file") from e
        except httpx.HTTPError as e:
            logger.error("Failed to connect to Document Ingestion Service: %s", e)
            raise IngestionServiceUnavailableError("Document Ingestion Service is unavailable") from e