from abc import ABC, abstractmethod
from io import BytesIO
from uuid import UUID

class BlobStorageClient(ABC):
    @abstractmethod
    async def upload_file(self, file_id: UUID, file_name: str, file: BytesIO) -> None:
        pass 
    
    @abstractmethod
    async def get_file_by_id(self, file_id: UUID):
        ...