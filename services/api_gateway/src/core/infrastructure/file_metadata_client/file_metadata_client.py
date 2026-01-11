from abc import ABC, abstractmethod


class FileMetadataClient(ABC):
    @abstractmethod
    async def get_user_files(self, user_id: str):
        ...
