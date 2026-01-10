import httpx
from uuid import UUID
from core.infrastructure.file_metadata_storage_client.file_metadata_storage_client import FileMetadataStorageClient
from auth.authorization_context import AuthorizationContext
from core.config import FileMetadataStorageConfig
from logging import getLogger


logger = getLogger(__name__)


class FileMetadataStorageClientImpl(FileMetadataStorageClient):
    def __init__(self, file_metadata_storage_client: FileMetadataStorageConfig,
                 authorization_context: AuthorizationContext):
        self._client = file_metadata_storage_client
        self._auth = authorization_context

    def _headers(self):
        user = self._auth.get_authorized_user()
        return {"Authorization": f"Bearer {user.raw_token}"}

    async def create_file(self, file_id: UUID, original_filename: str, content_type: str | None):
        logger.info(f"post url: {self._client.base_url}/files/")
        async with httpx.AsyncClient() as client:
            await client.post(
                f"{self._client.base_url}/files/",
                headers=self._headers(),
                json={
                    "id": str(file_id),
                    "user_id": self._auth.get_authorized_user().user_id,
                    "original_filename": original_filename,
                    "content_type": content_type,
                    "blob_url": None,
                    "processing_status": "PENDING",
                    "created_at": None,
                    "updated_at": None,
                },
            )

    async def update_status(self, file_id: UUID, status: str, blob_url: str | None = None):
        logger.info(f"patch url: {self._client.base_url}/files/status/{file_id}")
        async with httpx.AsyncClient() as client:
            await client.patch(
                f"{self._client.base_url}/files/status/{file_id}",
                headers=self._headers(),
                params={"status": status},
            )
