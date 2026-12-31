"""Optional request example; requires a verified path supplied by the operator."""
import os
from orbistats_examples import ApiClient, ClientConfig

base_url = os.environ.get("ORBISTATS_BASE_URL")
api_path = os.environ.get("ORBISTATS_API_PATH")
if not base_url or not api_path:
    raise SystemExit("Set ORBISTATS_BASE_URL and ORBISTATS_API_PATH from the verified API contract.")

config = ClientConfig(
    base_url=base_url,
    api_path=api_path,
    customer_key=os.environ.get("ORBISTATS_CUSTOMER_KEY"),
)
response = ApiClient(config).get()
print("HTTP status:", response.status_code)
print("Response type:", type(response.body).__name__)
