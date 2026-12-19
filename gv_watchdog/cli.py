"""Validate an observed STOP counter. No observation means no clearance."""
import json
import sys
from datetime import date
from pathlib import Path

COUNTER = "post_stop_commits"
EXIT = {"OK": 0, "FAIL": 1, "UNKNOWN": 2}


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def load(path):
    source = Path(path)
    if not source.is_file():
        raise ValueError("expected a metrics file")
    with source.open("rb") as stream:
        raw = stream.read(1_048_577)
    if len(raw) > 1_048_576:
        raise ValueError("oversized snapshot")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_keys)


def evaluate(metrics):
    if not isinstance(metrics, dict):
        return "UNKNOWN", "Expected a JSON object"
    count = metrics.get(COUNTER)
    if type(count) is not int or count < 0:
        return "UNKNOWN", "Missing or invalid post_stop_commits"
    if count > 0:
        return "FAIL", "Post-STOP action recorded"
    if set(metrics) != {COUNTER}:
        return "UNKNOWN", "Unexpected evidence fields"
    return "OK", "Zero post-STOP actions reported"


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        status, message = "UNKNOWN", "Usage: gv-watchdog METRICS.json"
    else:
        try:
            status, message = evaluate(load(args[0]))
        except (OSError, ValueError, RecursionError, OverflowError):
            status, message = "UNKNOWN", "Unreadable or ambiguous metrics"
    print(json.dumps({"date": str(date.today()), "status": status, "message": message}))
    return EXIT[status]


if __name__ == "__main__":
    sys.exit(main())
