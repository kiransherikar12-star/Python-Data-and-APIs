import requests
import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_jsonplaceholder_posts(limit: int = 20) -> pd.DataFrame:
    """Fetch JSON records from a public demo REST API and return a DataFrame."""
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()
    payload = response.json()

    if not isinstance(payload, list):
        raise ValueError("Unexpected API response: expected a JSON list.")

    return pd.json_normalize(payload[:limit])
