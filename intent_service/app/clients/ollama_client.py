from .base import BaseClient

class OllamaClient(BaseClient):
    def __init__(self, base_url: str, model_name: str):
        super().__init__(base_url)
        self.model_name = model_name

    def chat(self, prompt: str) -> str:
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False
        }
        # Thêm header để bypass Pinggy warning page
        result = self.post("/api/chat", payload, headers={
            "X-Pinggy-No-Screen": "true",
            "Content-Type": "application/json"
        })
        if result:
            return result["message"]["content"]
        return ""