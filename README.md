# GV Watchdog

[![GV Watchdog](https://github.com/willshacklett/gv-watchdog/actions/workflows/gv-watchdog.yml/badge.svg)](RUN_URL_HERE)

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

---

## Live Enforcement Proof (GitHub Actions)

GV Watchdog is enforced directly in CI.

The pipeline below demonstrates:

- ❌ An intentional failure when GV detects survivability risk  
- ✅ A successful run after enforcement logic is restored  

This proves GV can deterministically **halt or allow deployment** based on system health.

![Live GV Watchdog enforcement proof] https://private-user-images.githubusercontent.com/234994532/540143049-53dc6dd2-f07a-4bfc-ba73-1efa4bea095c.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3NjkyNzU1NjUsIm5iZiI6MTc2OTI3NTI2NSwicGF0aCI6Ii8yMzQ5OTQ1MzIvNTQwMTQzMDQ5LTUzZGM2ZGQyLWYwN2EtNGJmYy1iYTczLTFlZmE0YmVhMDk1Yy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYwMTI0JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MDEyNFQxNzIxMDVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT0zNTg1M2Y5ZTBjNTViOWVjMzViYTcxODFkNWExMDk0ZTI3OWM0Y2VmYzIxMmY2MjNjODBiYjE0YWYyOWMwY2Y2JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCJ9.QqsU7U9liXrhFMFMYX59Kc3F7Jd3HxC72uDdUcbgc28

---

## Usage

### Local
```bash
pip install gv-watchdog
gv-watchdog
