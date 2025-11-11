from dependency_injector import containers, providers

from file_converter.service_layer.converter_service import ConversionService
from docling.document_converter import DocumentConverter
from file_converter.infrastructure.converter.docling_converter import DoclingConverter


class Container(containers.DeclarativeContainer):
    docling = (providers.Singleton(DocumentConverter),)
    converter = (providers.Singleton(DoclingConverter, docling_converter=docling),)
    conversion_service = providers.Singleton(ConversionService, converter=converter)


def inject_dependencies():
    container = Container()
    container.wire(modules=['file_converter.api.code_interface.converter_interface'])
    return container
