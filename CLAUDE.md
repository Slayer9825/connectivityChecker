# Project instructions for Claude

## What this project is

A Python script that checks whether a network allows a connected device to work: DNS, port reachability, latency and captive portal detection. Its output is a plain-English report a non-technical customer or their IT team can act on. See README.md.

## Current state

- **Port reachability is built.** `check_port()` makes a timed TCP connect to each port in the `PORTS` dict (443, 53, 21, 23, 5000, 50111).
- **Test host:** all ports are tested against `portquiz.net`, a public server that listens on every TCP port. Its name is in `TEST_HOST`.
- **Demo blocked port:** 50111 is blocked by an outbound Windows Firewall rule on my machine. On any other machine it will show as Open.
- **Local firewall blocks:** a block by Windows Firewall on this computer gives WinError 10013 (`PermissionError`). `check_port()` catches it separately and reports `Blocked`.
- **Settings:** `TIMEOUT_SECONDS` = 5 and `SLOW_THRESHOLD_MS` = 3000, both defined at the top of the file.
- **Not built yet:** DNS resolution, latency and captive portal checks.

## About me

- I'm a support engineer with strong experience in network troubleshooting (NAT, port forwarding, router issues) and APIs.
- I'm more fluent in JavaScript than Python. When you introduce a Python concept I may not know, explain it briefly, and compare it to the JavaScript equivalent where that helps.
- I need to be able to explain every line of this code in an interview. Prefer clear, simple code over clever code.

## Rules

- **Standard library only** in `connectivity_checker.py`. No third-party packages. Tests may use `pytest`.
- **Keep it to one main file** unless I agree to split it.
- **One check at a time.** Propose an approach before writing code, keep each change small, and stop after each check so I can run it, review it and commit it.
- **Explain changes.** After editing, summarise what changed and why in a few sentences.
- **Don't commit or push.** I review and commit myself.
- **Every check returns a `CheckResult`** with a name, a status, a short detail and, where there's something to act on, plain-English advice on what to ask IT to change. Use the status constants defined at the top of `connectivity_checker.py`:
  - `Open`: connected normally. No advice needed.
  - `Open_Slow` ("Open - Slow Response"): connected, but slower than `SLOW_THRESHOLD_MS`.
  - `Blocked`: the connection was actively refused (TCP reset), or a firewall on this computer stopped it (`PermissionError`).
  - `Timed_Out`: no reply within the timeout, usually a firewall silently dropping the traffic.
  - `Error`: the test itself couldn't run, for example because a DNS lookup failed or there was no network.
- **Don't decide which ports are required.** Port advice stays neutral ("If the device needs X, ensure outbound TCP N is allowed") until I say which ports must be open.
- **Never hang.** Every network call must have a timeout.
- **Only test against hosts that are meant for it** (public test endpoints or ones I own). No scanning of networks or hosts we don't control.
- **No real customer data** anywhere in the repo.

## Testing

- Tests live in `tests/` and run with `python -m pytest` from the project folder. Plain `pytest` can't import `connectivity_checker`, because it doesn't add the project folder to Python's import path.
- Port check tests are in `tests/test_check_port.py`.
- Prefer tests that don't need the internet (mock or use localhost) so they're reliable.
- When fixing a bug, add a test that fails before the fix and passes after.
