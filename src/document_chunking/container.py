from dependency_injector import containers, providers 

from document_chunking.service_layer.chunking_service import ChunkingService
from document_chunking.infrastructure.chunker.ai_chunking_recursive_chunker import Chunker

class Container(containers.DeclarativeContainer):
    chunker = providers.Singleton(Chunker)
    chunking_service = providers.Singleton(ChunkingService, chunker=chunker)

def inject_dependencies():
    container = Container()
    container.wire(modules=["document_chunking.api.controller.chunking"])
    return container