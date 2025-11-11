from fastapi.routing import APIRouter
from fastapi import FastAPI, UploadFile, File
from io import BytesIO
from dependency_injector.wiring import inject, Provide
from file_converter.service_layer.converter_service import ConversionService
from file_converter.container import Container

router = APIRouter(prefix="/converter", tags=["converter"])

@router.post("/parse")
@inject
async def convert_document(
    file: UploadFile = File(...),
    conversion_service: ConversionService = Provide[Container.conversion_service]

) -> str:
    """ Convert document to markdown format """
    try:
        file_content = await file.read()
        file_like = BytesIO(file_content)
        return conversion_service.convert_file_to_markdown(file_like)
    
    except Exception as e:
        return {"error": str(e)}