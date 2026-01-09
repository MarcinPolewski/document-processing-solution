from abc import ABC, abstractmethod
from file_metadata import FileMetadata
import uuid


class GenericFileMetadataDBClient(ABC):
    @abstractmethod
    def add_file(self, file: FileMetadata) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_user_files(self, user_id: uuid.UUID) -> list[FileMetadata]:
        raise NotImplementedError
