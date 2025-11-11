from abc import ABC, abstractmethod
from io import BytesIO


class FileConverter(ABC):
    def convert_file_to_markdown(file: BytesIO) -> str: ...
