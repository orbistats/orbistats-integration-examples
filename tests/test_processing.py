import unittest
from orbistats_examples.processing import IdempotentProcessor


class ProcessingTests(unittest.TestCase):
    def test_duplicate_is_not_applied_twice(self):
        p = IdempotentProcessor()
        payload = {"synthetic": True}
        self.assertTrue(p.process("source-event-1", payload).accepted)
        self.assertFalse(p.process("source-event-1", payload).accepted)
        self.assertEqual(p.processed_count, 1)

    def test_event_identity_required(self):
        with self.assertRaises(ValueError):
            IdempotentProcessor().process("", {})

    def test_payload_must_be_mapping(self):
        with self.assertRaises(TypeError):
            IdempotentProcessor().process("evt-1", [])
