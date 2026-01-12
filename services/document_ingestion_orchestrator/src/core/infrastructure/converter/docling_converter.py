from __future__ import annotations
from typing import TYPE_CHECKING
from docling.datamodel.base_models import DocumentStream
from core.infrastructure.converter.converter import FileConverter

if TYPE_CHECKING:
    from docling.document_converter import DocumentConverter
    from io import BytesIO

class DoclingConverter(FileConverter):
    def __init__(self, docling_converter: DocumentConverter):
        self._docling_converter = docling_converter

    def convert_to_markdown(self, file: BytesIO, filename:str) -> str:
        document_stream = DocumentStream(name=filename, stream=file)
        conversion_result = self._docling_converter.convert(document_stream)
        return conversion_result.document.export_to_markdown()
