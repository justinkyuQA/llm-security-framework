from llmsec.engine.mri.scanner import run_mri_scan
from llmsec.engine.scoring.metrics import score_run
from llmsec.engine.security.injection import detect_injection

def execute_pipeline(input_data):
    scan = run_mri_scan(input_data)
    score = score_run(scan)
    security = detect_injection(input_data)

    return {
        "scan": scan,
        "score": score,
        "security": security
    }
