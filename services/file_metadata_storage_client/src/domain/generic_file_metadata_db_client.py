from abc import ABC, abstractmethod
from file_metadata import FileMetadata


class GenericFileMetadataDBClient(ABC):
    @abstractmethod
    def add_file(self, file: FileMetadata) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_user_files(self, user_id: str) -> list[FileMetadata]:
        raise NotImplementedError
