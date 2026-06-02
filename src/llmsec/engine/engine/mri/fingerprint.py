import hashlib

def embed(text):
    # lightweight deterministic embedding surrogate
    h = hashlib.sha256(text.encode()).hexdigest()
    return [int(h[i:i+2], 16) for i in range(0, 32, 2)]


def fingerprint_run(run):
    vectors = []

    for probe in run:
        for r in probe["responses"]:
            vectors.append(embed(r["response"]))

    return vectors
