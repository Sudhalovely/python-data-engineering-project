class PipelineError(Exception):
    """Base exception for pipeline failures."""

class IngestionError(PipelineError):
    """Raised when a source cannot be retrieved."""

class ValidationError(PipelineError):
    """Raised when data fails schema or business rules."""

class LoadError(PipelineError):
    """Raised when curated data cannot be loaded."""
