-- Initialize pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;


-- Create database
-- CREATE DATABASE IF NOT EXISTS vect_db;

-- Create a sample table for document embeddings
CREATE TABLE IF NOT EXISTS document_embeddings (
    id SERIAL PRIMARY KEY,
    file_id VARCHAR(255) NOT NULL,
    chunk_text TEXT,
    embedding vector(384), -- Adjust dimension based on your embedding model
    metadata JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create an index for similarity search (HNSW is generally faster for high-dimensional vectors)
CREATE INDEX IF NOT EXISTS idx_document_embeddings_vector 
ON document_embeddings USING hnsw (embedding vector_cosine_ops);

-- Create an index on document_id for faster filtering
CREATE INDEX IF NOT EXISTS idx_document_embeddings_doc_id 
ON document_embeddings (document_id);

-- Grant permissions
GRANT ALL PRIVILEGES ON TABLE document_embeddings TO postgres;
GRANT USAGE, SELECT ON SEQUENCE document_embeddings_id_seq TO postgres;