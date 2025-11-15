from abc import ABC, abstractmethod


class DocumentProcessor(ABC):
    @abstractmethod
    def process_document(self, document_in_markdown: str) -> None: ...
