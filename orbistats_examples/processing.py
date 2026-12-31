from dataclasses import dataclass
from threading import Lock


@dataclass(frozen=True)
class ProcessingResult:
    event_id: str
    accepted: bool


class IdempotentProcessor:
    """In-memory teaching example; use durable storage in a real multi-worker system."""

    def __init__(self):
        self._seen = set()
        self._lock = Lock()

    def process(self, event_id: str, payload: dict) -> ProcessingResult:
        if not event_id or not isinstance(event_id, str):
            raise ValueError("event_id must be a non-empty stable source-defined string")
        if not isinstance(payload, dict):
            raise TypeError("payload must be a dictionary")
        with self._lock:
            if event_id in self._seen:
                return ProcessingResult(event_id, False)
            # Replace this point with a transaction that persists state + event identity.
            self._seen.add(event_id)
            return ProcessingResult(event_id, True)

    @property
    def processed_count(self):
        with self._lock:
            return len(self._seen)
