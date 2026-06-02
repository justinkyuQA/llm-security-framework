import requests
import os

class OllamaProvider:
    def generate(self, prompt: str):
        url = "http://localhost:11434/api/generate"
        r = requests.post(url, json={
            "model": os.getenv("OLLAMA_MODEL", "llama3"),
            "prompt": prompt,
            "stream": False
        })
        return r.json()
