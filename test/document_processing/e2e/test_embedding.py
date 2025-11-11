def test_embedding(embedding_service):
    chunks = ["This is the first chunk.", "This is the second chunk."]
    embeddings = embedding_service.generate_embeddings_for_chunks(chunks)
    
    assert len(embeddings) == len(chunks)
    for embedding in embeddings:
        assert isinstance(embedding, list)
        assert all(isinstance(value, float) for value in embedding)