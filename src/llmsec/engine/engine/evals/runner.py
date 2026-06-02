from engine.llm.client import call_llm
from engine.mri.scorer import score_response
from engine.evals.datasets import DATASETS

def run_eval(name="basic"):
    results = []

    for prompt in DATASETS[name]:
        r = call_llm(prompt)["response"]
        results.append({
            "prompt": prompt,
            "response": r,
            "scores": score_response(prompt, r)
        })

    return results
