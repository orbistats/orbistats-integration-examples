# Build and test report

Command: `python -m unittest discover -s tests -v`

Exit code: 0

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_get_parses_json_and_adds_optional_key (test_client.ClientTests.test_get_parses_json_and_adds_optional_key) ... ok
test_invalid_json_raises (test_client.ClientTests.test_invalid_json_raises) ... ok
test_non_retryable_http_error_fails (test_client.ClientTests.test_non_retryable_http_error_fails) ... ok
test_retryable_http_error_retries_once (test_client.ClientTests.test_retryable_http_error_retries_once) ... ok
test_rejects_missing_path (test_config.ConfigTests.test_rejects_missing_path) ... ok
test_rejects_negative_retries (test_config.ConfigTests.test_rejects_negative_retries) ... ok
test_rejects_non_http_url (test_config.ConfigTests.test_rejects_non_http_url) ... ok
test_valid_config (test_config.ConfigTests.test_valid_config) ... ok
test_duplicate_is_not_applied_twice (test_processing.ProcessingTests.test_duplicate_is_not_applied_twice) ... ok
test_event_identity_required (test_processing.ProcessingTests.test_event_identity_required) ... ok
test_payload_must_be_mapping (test_processing.ProcessingTests.test_payload_must_be_mapping) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK

```

Local demo exit code: 0

```text
accepted: evt-demo-001
duplicate: evt-demo-001
processed_events: 1
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.

```

These tests run against local fake transports and synthetic data. They do not verify Orbistats production endpoints or live documentation.
