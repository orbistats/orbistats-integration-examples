import io
import unittest
from urllib.error import HTTPError
from orbistats_examples.client import ApiClient
from orbistats_examples.config import ClientConfig
from orbistats_examples.errors import ApiError


class FakeResponse:
    status = 200
    headers = {"Content-Type": "application/json"}
    def __init__(self, body=b'{"ok":true}'):
        self.body = body
    def read(self):
        return self.body
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False


class ClientTests(unittest.TestCase):
    def test_get_parses_json_and_adds_optional_key(self):
        captured = {}
        def opener(request, timeout):
            captured["url"] = request.full_url
            captured["key"] = request.get_header("X-customer-key")
            captured["timeout"] = timeout
            return FakeResponse()
        client = ApiClient(ClientConfig("https://example.test", "/resource",
                                        customer_key="secret-placeholder"),
                           opener=opener)
        result = client.get(query={"page": 2})
        self.assertEqual(result.body, {"ok": True})
        self.assertEqual(captured["key"], "secret-placeholder")
        self.assertIn("page=2", captured["url"])

    def test_invalid_json_raises(self):
        client = ApiClient(ClientConfig("https://example.test", "/resource"),
                           opener=lambda *a, **k: FakeResponse(b"not-json"))
        with self.assertRaises(ApiError):
            client.get()

    def test_retryable_http_error_retries_once(self):
        calls = {"n": 0}
        def opener(request, timeout):
            calls["n"] += 1
            if calls["n"] == 1:
                raise HTTPError(request.full_url, 503, "unavailable", {}, io.BytesIO())
            return FakeResponse()
        client = ApiClient(ClientConfig("https://example.test", "/resource",
                                        max_retries=1, backoff_seconds=0),
                           opener=opener, sleep=lambda _: None, random_fn=lambda: 0)
        self.assertEqual(client.get().status_code, 200)
        self.assertEqual(calls["n"], 2)

    def test_non_retryable_http_error_fails(self):
        def opener(request, timeout):
            raise HTTPError(request.full_url, 401, "unauthorized", {}, io.BytesIO())
        client = ApiClient(ClientConfig("https://example.test", "/resource"),
                           opener=opener)
        with self.assertRaises(ApiError) as ctx:
            client.get()
        self.assertEqual(ctx.exception.status_code, 401)
