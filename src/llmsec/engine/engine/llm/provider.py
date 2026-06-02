import os
import requests

def _ollama_alive(url: str):
    try:
        r = requests.get(url.replace("/api/generate", "/api/tags"), timeout=1)
        return r.status_code == 200
    except Exception:
        return False


def get_provider():
    """
    Priority order:
    1. User override (LLM_PROVIDER)
    2. OpenAI if key exists
    3. Ollama if running
    4. fallback = openai (will error later if misconfigured)
    """

    override = os.getenv("LLM_PROVIDER")
    if override:
        return override

    # If OpenAI key exists, prefer it
    if os.getenv("OPENAI_API_KEY"):
        return "openai"

    # Try Ollama
    url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    if _ollama_alive(url):
        return "ollama"

    # safe default
    return "openai"
