import requests
from typing import Optional

class BaseClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def post(self, path: str, payload: dict, 
             timeout: int = 60, headers: dict = None) -> Optional[dict]:
        default_headers = {
            "Content-Type": "application/json",
            "X-Pinggy-No-Screen": "true"
        }
        if headers:
            default_headers.update(headers)
        try:
            response = requests.post(
                f"{self.base_url}{path}",
                json=payload,
                headers=default_headers,
                timeout=timeout
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[BaseClient] Error: {e}")
            return None