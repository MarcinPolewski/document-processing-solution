from abc import ABC, abstractmethod

class FileIngestionClient(ABC):
    @abstractmethod
    async def ingest_file(self, file, file_name) -> str:
        """Ingests a file and returns its unique identifier."""
        pass