from abc import ABC, abstractmethod
from uuid import UUID


class FileMetadataStorageClient(ABC):
    @abstractmethod
    async def create_file(
        self,
        file_id: UUID,
        original_filename: str,
        content_type: str | None,
    ) -> None:
        pass

    @abstractmethod
    async def update_status(
        self,
        file_id: UUID,
        status: str,
    ) -> None:
        pass
