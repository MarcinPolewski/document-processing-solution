from abc import ABC, abstractmethod
from io import BytesIO


class VectorStore(ABC):
    @abstractmethod
    def store_embedding(self, document_id: str, embedding: list[float], text: str) -> None: ...
