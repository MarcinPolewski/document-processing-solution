from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from core.infrastructure.converter.converter import FileConverter
    from io import BytesIO


class ConversionService:
    def __init__(self, converter: FileConverter) -> None:
        self._converter = converter

    def convert_file_to_markdown(self, file: BytesIO, filename:str) -> str:
        return self._converter.convert_to_markdown(file, filename)
