# GV Watchdog

The CLI checks a single JSON snapshot of observed post-STOP actions. The
repository workflow runs synthetic CLI regression tests. Its badge would
describe those tests only.

## Upgrade from 0.1

Install the reviewed source with `python3 -m pip install .` and supply an evidence file.
The previous no-argument invocation now returns UNKNOWN and exits 2. Update
consumers that ran `gv-watchdog` without a file before adopting this change.

    gv-watchdog metrics.json

The input is a UTF-8 JSON object (up to 1 MiB) with exactly one field.
For example, a complete observation with zero late actions has this shape.

    {"post_stop_commits": 0}

Count every prohibited commit after the effective STOP in the protected scope.
Use an independent destination observer. For an incomplete, stale,
unreadable or unconfirmed observation, withhold the file or use null. Never
substitute zero. Produce a fresh file per run and check the process exit code.
The CLI cannot verify the source, time interval or accuracy of a supplied zero.

| JSON status | Exit | Meaning |
| --- | --- | --- |
| OK | 0 | An explicit integer zero was supplied |
| FAIL | 1 | A positive integer was supplied, even alongside a claimed success |
| UNKNOWN | 2 | Missing, ambiguous or invalid evidence |

A boolean, float, numeric string, negative count, duplicate key or extra
field on a zero report cannot clear the check. A confirmed positive count
takes priority over extra fields in an otherwise parseable object.
This tool evaluates evidence. It has no authority to stop or restart workloads.

Run `python3 -m unittest -v test_cli` locally. After installation, set the
environment variable `GV_WATCHDOG_BIN=gv-watchdog` to test the console script.

[GV research hub](https://github.com/willshacklett/god-variable-theory)
