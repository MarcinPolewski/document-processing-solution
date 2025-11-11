from abc import ABC, abstractmethod
from io import BytesIO


class VectorStore(ABC):
    @abstractmethod
    def store_embedding(document_id: str, embedding: list[float], text: str) -> None: ...
