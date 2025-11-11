from document_ingestion_orchestrator.domain.file_converter import FileConverter
from io import BytesIO

from file_converter.api.code_interface.converter_interface import convert_file


class FileConverterCodeInterface(FileConverter):
    def convert_file_to_markdown(self, file_bytes: BytesIO) -> str:
        return convert_file(file_bytes)
