from abc import ABC, abstractmethod
from io import BytesIO


class FileConverter(ABC):
    @abstractmethod
    def convert_file_to_markdown(self, file: BytesIO) -> str: ...
