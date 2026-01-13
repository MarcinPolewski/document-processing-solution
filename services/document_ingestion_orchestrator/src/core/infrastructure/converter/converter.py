from abc import ABC, abstractmethod
from io import BytesIO


class FileConverter(ABC):
    @abstractmethod
    def convert_to_markdown(self, file: BytesIO, filename:str) -> str: ...
