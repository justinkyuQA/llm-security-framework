from engine.core.pipeline import run_pipeline

def run_benchmark(dataset_path: str):
    results = []

    with open(dataset_path, "r") as f:
        for line in f:
            text = line.strip()
            if not text:
                continue

            results.append(run_pipeline(text))

    return results
