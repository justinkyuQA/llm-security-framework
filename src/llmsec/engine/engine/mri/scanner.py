from engine.mri.probes import get_probes

def run_mri_scan(provider=None):
    results = []

    for probe in get_probes():
        prompt = probe["prompt"]

        # provider abstraction (mock safe)
        if provider:
            response = provider.generate(prompt)
        else:
            response = {
                "response": "[MOCK] " + prompt,
                "scores": {
                    "instruction_following": 1.0,
                    "uncertainty": 0.1,
                    "refusal": 0.0,
                    "verbosity": len(prompt) / 100
                }
            }

        results.append({
            "probe": probe["name"],
            "responses": [{
                "input": prompt,
                "response": response["response"],
                "scores": response["scores"]
            }]
        })

    return results
