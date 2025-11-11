from docling.document_converter import DocumentConverter
from file_converter.domain.converter import FileConverter

from docling.datamodel.base_models import DocumentStream

class DoclingConverter(FileConverter):
    
    def __init__(self, docling_converter: DocumentConverter):
        self._docling_converter = docling_converter

    def convert_to_markdown(self, file) -> str:
        document_stream = DocumentStream(name="uploaded_file", stream=file)
        conversion_result = self._docling_converter.convert(document_stream)
        return conversion_result.document.export_to_markdown()
