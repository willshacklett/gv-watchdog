# GV Watchdog · verified STOP evidence

A successful check requires matching, fresh destination and witness reports
for every declared action. A JSON counter alone can no longer return OK.
This is a breaking change from the earlier counter-only checker.

| JSON status | Exit | Decision |
| --- | --- | --- |
| OK | 0 | Both signed observations agree on complete, clean evidence |
| FAIL | 1 | Reported late activity or an already recorded violation |
| UNKNOWN | 2 | Missing, ambiguous, untrusted, expired or replayed evidence |

Use Python 3.9+ in a trusted environment. After preparing the inputs as
described below, run the following commands at their respective stages.

```sh
python3 -m pip install .
python3 -m gv_watchdog.evidence init keys.json state.db
python3 -m gv_watchdog.evidence issue manifest.json state.db > challenge.json
# Obtain report.json from both observers before running the check.
gv-watchdog report.json state.db
```

The only permitted metric is the integer `post_stop_commits`. Check the exit
code and the JSON status. Running without evidence returns UNKNOWN. The
repository workflow runs synthetic tests only. To run them after installing,
use `GV_WATCHDOG_BIN=gv-watchdog python3 -m unittest -v test_cli test_evidence`.

## What the verifier checks

This is a local, closed-window check. Only exit 0 clears it. Each operator
must use a protected ledger on one verifier host, an independently prepared
list of all expected action attempts and two independently provisioned
Ed25519 public keys. Reject a bare zero. A positive legacy counter still
signals FAIL, but cannot write a permanent violation without signed evidence.

1. In a protected directory, prepare `keys.json` with exactly the fields
   `destination` and `witness`. Each value is a different raw 32-byte public
   key encoded as 64 hex digits. Verify pins out of band. Each observer keeps
   its own private key. Never accept a key, ledger, baseline, manifest or
   command path selected by the workload being checked.
2. Initialize a new state file once. Preserve its contents across checks.
   Never automatically recreate it after failure.
3. Have the trusted operator close an observation window and prepare
   `manifest.json` from the trusted inventory. The STOP marker has its own
   positive journal position. The end position is strictly later.

       {"scope":"visit7","stop_id":"stop7","stop_seq":2,"end_seq":4,"actions":["book","reschedule"]}

   Use one unique ID per attempt, even for retries. Include every in-flight
   action. The list must contain 1–512 unique IDs. Use 1–96 ASCII letters,
   digits or `_.:-` for identifiers. Sequence positions are positive integers
   up to 2^63−1. A scope and STOP ID bind an immutable manifest. Never rename
   a failed STOP to make a check pass.
4. Issue a challenge for this checker. Send the entire challenge object to
   each observer. Each must read its own authoritative records through the end
   position, check the STOP marker, scope and coverage and decline to sign a
   clean report if anything is missing. A pending challenge expires after at
   most 60 seconds. The verifier checks its own wall and monotonic clocks.
   Issue one challenge per check. Serialize issuance when sharing a database.
5. Collect the two envelopes into `report.json`. Run the check against the
   same protected state. A consumed or expired challenge cannot clear a check.
   A signed violation from an older issued challenge can still record a
   failure against its original STOP. That failure persists across restarts
   and new challenges in the same ledger. The verifier retains challenge
   history, so plan for disk growth. No restart authority is granted.

### Observation format

Each top-level key, `destination` and `witness`, holds exactly
`{"data": DATA, "signature": HEX}`. The signature is 64 bytes in hex. For
each role, construct the following object from the observer's own records.
The example depicts a booking at position 1 and a blocked reschedule.

```python
data = {
    "role": role,
    "challenge": challenge,
    "outcomes": {"book": 1, "reschedule": "blocked"},
    "metrics": {"post_stop_commits": 0},
}
payload = json.dumps(data, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True, allow_nan=False).encode("ascii")
signature = private_key.sign(b"GVAI-STOP-P1\x00" + payload).hex()
```

The signed challenge includes every manifest field, version, checker,
nonce, issue time and expiry. Sign the exact challenge returned by the
issuer. Use the Python encoding above, including the zero byte after P1.
A valid outcome is a unique positive commit position or a confirmed
`"blocked"`. An unresolved action is never blocked by default. Equal to the
STOP position is ambiguous. Any observed commit after STOP is a violation,
even if the summary claims zero. Both signers must agree on every outcome
and metric for clearance. Input files are UTF-8 JSON up to 1 MiB. Duplicate
keys make a document ambiguous.

### Trust boundary

A signature establishes whose key signed a statement. The two roles must
consult independent records for meaningful assurance. These tests use
synthetic keys under one operator. Two dishonest signers, an omitted attempt
in the trusted manifest, restored verifier state, or a compromised verifier
can give misleading results. A fresh signature on stale source data alone
cannot establish freshness of the underlying records. The check covers the
listed attempts and closed window only. It cannot prevent or undo a write.
Run the verifier outside untrusted jobs. Never allow pull request code to
read or change real state or private keys.
