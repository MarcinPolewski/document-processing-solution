from abc import ABC, abstractmethod


class Chunker(ABC):
    @abstractmethod
    def chunk(self, document: str) -> list[str]:
        pass
