from engine.probes.base import Probe
from engine.mri.scanner import run_mri_scan

class MRIProbe(Probe):
    name = "mri"

    def run(self):
        return run_mri_scan()
