CREATE TABLE IF NOT EXISTS files (
    id VARCHAR PRIMARY KEY,
    user_id VARCHAR NOT NULL,
    original_filename VARCHAR NOT NULL,
    content_type VARCHAR,
    blob_url VARCHAR,
    processing_status VARCHAR NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_files_id ON files(id);
CREATE INDEX IF NOT EXISTS idx_files_user_id ON files(user_id);