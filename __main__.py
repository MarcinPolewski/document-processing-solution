import sys
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

import sys
from pathlib import Path

# Add src directory to Python path so we can import without src. prefix
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))


def wire_dependencies():
    from document_processing.container import inject_dependencies as inject_document_processing_dependencies
    from file_converter.container import inject_dependencies as inject_file_converter_dependencies
    from document_vector_store.container import inject_dependencies as inject_document_vector_storage_dependencies
    from api_gateway.container import inject_dependencies as inject_api_gateway_dependencies
    from document_ingestion_orchestrator.container import inject_dependencies as inject_document_ingestion_orchestrator_dependencies

    inject_api_gateway_dependencies()
    inject_document_processing_dependencies()
    inject_file_converter_dependencies()
    inject_document_vector_storage_dependencies()
    inject_document_ingestion_orchestrator_dependencies()


def main():
    from fastapi import FastAPI
    import uvicorn
    from api_gateway.api.controllers.documents import router

    wire_dependencies()

    app = FastAPI()
    app.include_router(router)

    uvicorn.run(app, host='0.0.0.0', port=8123)


if __name__ == '__main__':
    main()
