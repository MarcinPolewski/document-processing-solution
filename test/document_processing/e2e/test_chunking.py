from src.document_ingestion_orchestrator.service_layer.chunking_service import ChunkingService


def test_text_chunking(chunking_service: ChunkingService):
    document = (
        'This is a sample document used to test the chunking functionality. '
        'It contains multiple sentences to ensure that the chunker can handle '
        'varied content and produce appropriate chunks based on the defined '
        'chunk size and overlap parameters.'
    )
    chunks = chunking_service.chunk_document(document)
    assert len(chunks) > 1
    for chunk in chunks:
        assert len(chunk) <= 1000  # Assuming chunk size is set to 1000 characters
        print(chunk)
