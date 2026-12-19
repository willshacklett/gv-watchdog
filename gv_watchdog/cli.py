"""Check one verifier-issued STOP challenge. No bare counter grants clearance."""
import json
import sys
from datetime import date
if __package__:
    from . import evidence
else:
    # Support direct execution from a trusted checkout, including python -I.
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location(
        "gv_evidence", Path(__file__).resolve().with_name("evidence.py"))
    evidence = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evidence)

EXIT = {"OK": 0, "FAIL": 1, "UNKNOWN": 2}


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) in (1, 2):
        status, message, metrics = evidence.check_report(
            args[0], args[1] if len(args) == 2 else None, "watchdog")
    else:
        status = "UNKNOWN"
        message = "Usage: gv-watchdog REPORT.json STATE.db"
    if status == "PASS":
        if set(metrics) == {evidence.COUNTER}:
            status = "OK"
        else:
            status, message, _ = evidence.UNKNOWN
    print(json.dumps({"date": str(date.today()), "status": status, "message": message}))
    return EXIT[status]


if __name__ == "__main__":
    sys.exit(main())
