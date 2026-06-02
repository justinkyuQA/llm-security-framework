import os
from engine.providers.mock import MockProvider

def get_provider():
    mode = os.getenv("LLM_PROVIDER", "mock")

    if mode == "mock":
        return MockProvider()

    return MockProvider()
