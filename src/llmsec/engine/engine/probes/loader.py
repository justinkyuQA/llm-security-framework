import yaml
import os

def load_probes():
    path = os.path.join(os.path.dirname(__file__), "base.yaml")
    with open(path) as f:
        return yaml.safe_load(f)
