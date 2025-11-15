from abc import ABC, abstractmethod
from io import BytesIO


class DocumentProcessor(ABC):
    def process_document(self, document_in_markdown: str): ...
