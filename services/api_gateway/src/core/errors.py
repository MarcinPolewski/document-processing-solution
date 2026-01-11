class IngestionError(Exception):
    """Base class for ingestion-related errors."""
    pass

class IngestionServiceUnavailableError(IngestionError):
    """Raised when the ingestion service is unavailable."""
    pass


class DigestionError(Exception):
    pass

class IDigestionServiceUnavailableError(DigestionError):
    pass