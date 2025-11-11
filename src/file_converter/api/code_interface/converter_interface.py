from dependency_injector.wiring import Provide, inject
from file_converter.service_layer.converter_service import ConversionService
from file_converter.container import Container
from io import BytesIO

@inject 
def convert_file(
    file: BytesIO,
    parsing_service: ConversionService = Provide[Container.conversion_service]
    ) -> str:
    return parsing_service.convert_file_to_markdown(file)