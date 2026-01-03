from abc import ABC, abstractmethod
from io import BytesIO
from uuid import UUID

class BlobStorageClient(ABC):
    @abstractmethod
    async def upload_file(self, file_id: UUID, file_name: str, file: BytesIO) -> None:
        pass 
