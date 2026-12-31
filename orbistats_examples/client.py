import json
import random
import time
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .config import ClientConfig
from .errors import ApiError


@dataclass(frozen=True)
class ApiResponse:
    status_code: int
    headers: dict
    body: object


class ApiClient:
    """Small read-oriented client. Paths and contracts must come from official docs."""

    RETRYABLE_STATUS = {408, 425, 429, 500, 502, 503, 504}

    def __init__(self, config: ClientConfig, *, opener=urlopen, sleep=time.sleep,
                 random_fn=random.random):
        self.config = config
        self._opener = opener
        self._sleep = sleep
        self._random = random_fn

    def _headers(self):
        headers = {"Accept": "application/json", "User-Agent": "orbistats-integration-examples/1.0"}
        # The customer-key header is optional because auth varies by documented endpoint.
        if self.config.customer_key:
            headers["X-Customer-Key"] = self.config.customer_key
        return headers

    def get(self, *, query=None):
        url = self.config.base_url.rstrip("/") + self.config.api_path
        if query:
            from urllib.parse import urlencode
            url += "?" + urlencode(query, doseq=True)
        request = Request(url, headers=self._headers(), method="GET")
        attempts = self.config.max_retries + 1
        for attempt in range(attempts):
            try:
                with self._opener(request, timeout=self.config.timeout_seconds) as response:
                    raw = response.read()
                    status = getattr(response, "status", 200)
                    headers = dict(response.headers.items()) if getattr(response, "headers", None) else {}
                try:
                    body = json.loads(raw.decode("utf-8")) if raw else None
                except (UnicodeDecodeError, json.JSONDecodeError):
                    raise ApiError("Response was not valid UTF-8 JSON", status_code=status)
                if status >= 400:
                    raise ApiError("HTTP request failed", status_code=status,
                                   retryable=status in self.RETRYABLE_STATUS)
                return ApiResponse(status, headers, body)
            except HTTPError as exc:
                retryable = exc.code in self.RETRYABLE_STATUS
                if not retryable or attempt == attempts - 1:
                    raise ApiError("HTTP request failed", status_code=exc.code,
                                   retryable=retryable) from exc
            except URLError as exc:
                if attempt == attempts - 1:
                    raise ApiError("Network request failed", retryable=True) from exc
            if attempt < attempts - 1:
                # Exponential backoff with bounded jitter; tune for your own SLO.
                delay = min(self.config.backoff_seconds * (2 ** attempt), 2.0)
                self._sleep(delay * (0.5 + self._random()))
        raise ApiError("Request attempts exhausted", retryable=True)
