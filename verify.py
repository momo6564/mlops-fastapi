import argparse

import requests

parser = argparse.ArgumentParser(description="Verify the Iris prediction endpoint.")
parser.add_argument("base_url", help="Base URL of the local API or Docker Space")
args = parser.parse_args()
url = args.base_url.rstrip("/") + "/predict"
response = requests.post(url, json={"feature_1": 5.1, "feature_2": 3.5}, timeout=60)
print(f"POST {url}")
print(f"HTTP {response.status_code} {response.reason}")
print(response.text)
response.raise_for_status()
if response.status_code != 200 or response.json() != {"prediction": "setosa"}:
    raise SystemExit("Unexpected prediction response")
