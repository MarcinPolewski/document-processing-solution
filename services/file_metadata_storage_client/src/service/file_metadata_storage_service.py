from typing import List
from domain.file_metadata import FileMetadata
from infrastructure.file_metadata_storage_client import FileMetadataStorageClient
import uuid
from datetime import datetime


class FileMetadataService:
    def __init__(self, db_client: FileMetadataStorageClient):
        self._db_client = db_client

    async def add_file_metadata(
        self,
        file_id: uuid,
        user_id: str,
        original_filename: str,
        content_type: str | None = None,
        blob_url: str | None = None
    ) -> FileMetadata:
        new_file = FileMetadata(
            id=file_id,
            user_id=user_id,
            original_filename=original_filename,
            content_type=content_type,
            blob_url=blob_url,
            processing_status="PENDING",
            created_at=datetime.now(),
            updated_at=None,
        )
        await self._db_client.add_file(new_file)
        return new_file

    async def get_user_files(self, user_id: str) -> List[FileMetadata]:
        return await self._db_client.get_user_files(user_id)

    async def update_processing_status(self, file_id: uuid.UUID, status: str) -> None:
        file = await self._db_client.get_file_by_id(file_id)
        if not file:
            raise ValueError("File not found")
        file.processing_status = status
        file.updated_at = datetime.now()
        await self._db_client.update_file(file)
