from engine.interpretation.analyze import analyze

def evaluate_file(path):
    results = []

    with open(path, "r") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            results.append(analyze(line))

    return results
