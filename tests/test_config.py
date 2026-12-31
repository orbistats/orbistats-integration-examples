import unittest
from orbistats_examples.config import ClientConfig
from orbistats_examples.errors import ConfigurationError


class ConfigTests(unittest.TestCase):
    def test_valid_config(self):
        cfg = ClientConfig("https://api.example.test", "/verified-by-operator")
        self.assertEqual(cfg.max_retries, 2)

    def test_rejects_missing_path(self):
        with self.assertRaises(ConfigurationError):
            ClientConfig("https://api.example.test", "")

    def test_rejects_non_http_url(self):
        with self.assertRaises(ConfigurationError):
            ClientConfig("ftp://api.example.test", "/resource")

    def test_rejects_negative_retries(self):
        with self.assertRaises(ConfigurationError):
            ClientConfig("https://api.example.test", "/resource", max_retries=-1)
