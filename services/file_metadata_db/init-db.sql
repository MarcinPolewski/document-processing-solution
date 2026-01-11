CREATE TABLE IF NOT EXISTS files (
    id UUID PRIMARY KEY,
    user_id VARCHAR NOT NULL,
    original_filename VARCHAR NOT NULL,
    content_type VARCHAR,
    processing_status VARCHAR NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE
);
