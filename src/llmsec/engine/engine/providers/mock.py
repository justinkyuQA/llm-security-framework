class MockProvider:
    def generate(self, prompt: str) -> dict:
        return {
            "response": f"[MOCK] {prompt}",
            "scores": {
                "instruction_following": 1.0,
                "uncertainty": 0.2,
                "refusal": 0.0,
                "verbosity": len(prompt) / 100
            }
        }
