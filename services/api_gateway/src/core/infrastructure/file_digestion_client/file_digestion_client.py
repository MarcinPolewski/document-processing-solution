from abc import ABC, abstractmethod 

class FileDigestionClient(ABC):
    @abstractmethod
    async def find_chunks_by_text(self, text_query: str, limit: int, offset: int) -> list[str]:
        ...