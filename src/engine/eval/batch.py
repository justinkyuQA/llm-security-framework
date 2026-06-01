from engine.core.pipeline import run_pipeline

def run_batch(file_path: str):
    results = []

    with open(file_path, "r") as f:
        for line in f:
            text = line.strip()
            if not text:
                continue
            results.append(run_pipeline(text))

    return results
