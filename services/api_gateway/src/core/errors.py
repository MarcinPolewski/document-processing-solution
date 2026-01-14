class IngestionError(Exception):
    """Base class for ingestion-related errors."""
    pass


class IngestionServiceUnavailableError(IngestionError):
    """Raised when the ingestion service is unavailable."""
    pass


class DigestionError(Exception):
    pass


class DigestionServiceUnavailableError(DigestionError):
    """Raised when the digestion service is unavailable."""
    pass


class FileMetadataError(Exception):
    """Base class for file metadata-related errors."""
    pass


class FileMetadataServiceUnavailableError(FileMetadataError):
    """Raised when the File Metadata service is unavailable."""
    pass
