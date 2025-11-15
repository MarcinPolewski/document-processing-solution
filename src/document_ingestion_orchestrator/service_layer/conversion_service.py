from document_ingestion_orchestrator.domain.converter import FileConverter
from io import BytesIO


class ConversionService:
    def __init__(self, converter: FileConverter) -> None:
        self._converter = converter

    def convert_file_to_markdown(self, file: BytesIO) -> str:
        return self._converter.convert_to_markdown(file)
