# GV Watchdog

[![GV Watchdog](https://github.com/willshacklett/gv-watchdog/actions/workflows/gv-watchdog.yml/badge.svg)](https://github.com/willshacklett/gv-watchdog/actions/runs/RUN_ID_HERE)

GV Watchdog is a lightweight, CI-native command-line tool for detecting **survivability drift**, **recovery margin loss**, and **irreversibility risk** in evolving systems.

It is designed to run **inside CI pipelines** (GitHub Actions, etc.) as a fast, deterministic signal — **not a dashboard**.

---

## What It Does

GV Watchdog evaluates system metrics over time and emits a **constraint-aware status report** that can be used to:

- Detect alignment decay
- Identify recovery margin erosion
- Track variance acceleration
- Flag irreversibility risk
- **Halt unsafe deployments automatically**

Output is **machine-readable JSON**, suitable for:

- CI enforcement
- Automated governance
- Safety audits
- Long-horizon system monitoring

---

## Why This Exists

Most CI checks answer: *“Did the tests pass?”*  
GV Watchdog answers: **“Is the system still survivable?”**

It focuses on **trend integrity**, not point-in-time correctness.

---

## Usage

### Local
```bash
pip install gv-watchdog
gv-watchdog
