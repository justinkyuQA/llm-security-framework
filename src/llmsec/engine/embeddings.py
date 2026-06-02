import hashlib
import numpy as np

def embed(text: str):
    h = hashlib.sha256(text.encode()).hexdigest()
    vec = [int(h[i:i+2], 16) for i in range(0, 32, 2)]
    return np.array(vec, dtype=float)


def run_embedding_matrix(run):
    vectors = []
    for probe in run:
        for r in probe["responses"]:
            vectors.append(embed(r["response"]))
    return np.array(vectors)
