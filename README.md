# GV Watchdog

![GV Watchdog](https://github.com/willshacklett/gv-watchdog/actions/workflows/gv-watchdog.yml/badge.svg)

**GV Watchdog** is a lightweight, CI-native command-line tool for detecting
**survivability drift, recovery margin loss, and irreversibility risk**
in evolving systems.

It is designed to run inside **GitHub Actions**, **CI pipelines**, or locally
as a fast signal — not a dashboard.

---

## What It Does

GV Watchdog evaluates system metrics over time and emits a **constraint-aware status report**:

- Alignment decay
- Recovery margin erosion
- Variance acceleration
- Irreversibility risk flags

The output is machine-readable **JSON**, suitable for:
- CI enforcement
- Automated governance
- System safety audits

---

## Installation

```bash
pip install git+https://github.com/willshacklett/gv-watchdog.git

---

## Live enforcement demo (proof)

Want to see GV Watchdog **halt CI when risk is detected** — then **pass once enforcement is restored**?

- Live demo repo: https://github.com/willshacklett/gv-live-demo
- Actions proof (fail → restore → pass):

![GV Watchdog CI enforcement proof](https://raw.githubusercontent.com/willshacklett/gv-live-demo/main/docs/actions-proof.png)
