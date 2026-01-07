
from auth.token_validation.authorization_context import AuthorizationContext
from core.config import DocumentDigestionServiceConfig
from core.errors import IDigestionServiceUnavailableError
from core.errors import DigestionError
from core.infrastructure.file_digestion_client.file_digestion_client import FileDigestionClient
import httpx

from logging import getLogger 

logger = getLogger(__name__)

class HttpxFileDigestionClient(FileDigestionClient):

    def __init__(self, document_digestion_service_config: DocumentDigestionServiceConfig, authorization_context: AuthorizationContext):
        self._config = document_digestion_service_config
        self._authorization_context = authorization_context
        self._transport = httpx.AsyncHTTPTransport(retries=3)

    def _prepare_request_heaaders(self) -> dict[str, str]:
        authorized_user = self._authorization_context.get_authorized_user()
        return {"Authorization": f"Bearer {authorized_user.raw_token}"}


    async def find_chunks_by_text(self, text_query: str, limit: int, offset: int) -> list[str]:
        # return ["abababa", "dadadada"]

        url = self._config.find_chunks_url
        headers = self._prepare_request_heaaders()
        payload = {
            "text_query": text_query,
            "limit": limit,
            "offset": offset
        }
        try:
            async with httpx.AsyncClient(transport=self._transport) as client:
                response = await client.post(url, json=payload, headers=headers)
                response.raise_for_status()
                response_data = response.json()
                return response_data["chunks"]

        except httpx.HTTPStatusError as e:
            logger.error("Error response from Document Ingestion Service: %s - %s", e.response.status_code, e.response.text)
            raise DigestionError("Failed to ingest file") from e
        except httpx.HTTPError as e:
            logger.error("Failed to connect to Document Ingestion Service: %s", e)
            raise IDigestionServiceUnavailableError("Document Ingestion Service is unavailable") from e