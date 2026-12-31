from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from orbistats_examples.processing import IdempotentProcessor

processor = IdempotentProcessor()
synthetic_payload = {"label": "SYNTHETIC_ONLY", "state": "illustrative"}
first = processor.process("evt-demo-001", synthetic_payload)
second = processor.process("evt-demo-001", synthetic_payload)

print(f"accepted: {first.event_id}" if first.accepted else f"duplicate: {first.event_id}")
print(f"duplicate: {second.event_id}" if not second.accepted else f"accepted: {second.event_id}")
print(f"processed_events: {processor.processed_count}")
