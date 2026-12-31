class ConfigurationError(ValueError):
    """Raised when required integration configuration is missing or unsafe."""


class ApiError(RuntimeError):
    """Structured API transport or HTTP failure."""

    def __init__(self, message: str, *, status_code=None, retryable=False):
        super().__init__(message)
        self.status_code = status_code
        self.retryable = retryable
