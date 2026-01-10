from abc import ABC, abstractmethod
from uuid import UUID


class FileMetadataStorageClient(ABC):
    @abstractmethod
    async def create_file(
        self,
        file_id: UUID,
        user_id: str,
        original_filename: str,
        content_type: str | None,
    ) -> None:
        pass

    @abstractmethod
    async def update_status(
        self,
        file_id: UUID,
        status: str,
        blob_url: str | None = None,
    ) -> None:
        pass
