from dataclasses import dataclass
from urllib.parse import urlparse
from .errors import ConfigurationError


@dataclass(frozen=True)
class ClientConfig:
    base_url: str
    api_path: str
    customer_key: str | None = None
    timeout_seconds: float = 10.0
    max_retries: int = 2
    backoff_seconds: float = 0.05

    def __post_init__(self):
        parsed = urlparse(self.base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ConfigurationError("base_url must be an absolute HTTP(S) URL")
        if not self.api_path or not self.api_path.startswith("/"):
            raise ConfigurationError("api_path must be an explicitly configured absolute path")
        if self.api_path.startswith("//"):
            raise ConfigurationError("api_path must not be protocol-relative")
        if self.timeout_seconds <= 0:
            raise ConfigurationError("timeout_seconds must be greater than zero")
        if self.max_retries < 0:
            raise ConfigurationError("max_retries cannot be negative")
        if self.backoff_seconds < 0:
            raise ConfigurationError("backoff_seconds cannot be negative")
