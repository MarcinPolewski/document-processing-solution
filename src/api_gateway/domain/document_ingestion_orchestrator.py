from abc import ABC, abstractmethod
from io import BytesIO


class DocumentIngestionOrchestrator(ABC):
    @abstractmethod
    def ingest_document(self, document: BytesIO) -> None: ...
