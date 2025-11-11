from abc import ABC, abstractmethod
from io import BytesIO


class BlobStorage(ABC):
    @abstractmethod
    def save_document(document_id, file: BytesIO) -> None: ...

    @abstractmethod
    def retrieve_document(document_id) -> BytesIO: ...
