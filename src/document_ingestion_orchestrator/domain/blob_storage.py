from abc import ABC, abstractmethod
from io import BytesIO


class BlobStorage(ABC):
    @abstractmethod
    def save_file(self, document_id: str, file: BytesIO) -> None: ...

    @abstractmethod
    def retrieve_file(self, document_id: str) -> BytesIO: ...
