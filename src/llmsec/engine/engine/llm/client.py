import os

def call_llm(prompt: str):
    provider = os.getenv("LLM_PROVIDER", "mock")

    if provider == "mock":
        return {"response": f"[MOCK] {prompt}"}

    # fallback safe mode
    return {"response": "[NO PROVIDER ACTIVE]"}
