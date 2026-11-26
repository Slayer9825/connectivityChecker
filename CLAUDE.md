# Project instructions for Claude

## What this project is

A Python script that checks whether a network allows a connected device to work: DNS, port reachability, latency and captive portal detection. Its output is a plain-English report a non-technical customer or their IT team can act on. See README.md.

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
- **Every check returns a result** with a status (PASS, WARN or FAIL), a short detail, and for WARN or FAIL, plain-English advice on what to ask IT to change.
- **Never hang.** Every network call must have a timeout.
- **Only test against hosts that are meant for it** (public test endpoints or ones I own). No scanning of networks or hosts we don't control.
- **No real customer data** anywhere in the repo.

## Testing

- Tests live in `tests/` and run with `pytest`.
- Prefer tests that don't need the internet (mock or use localhost) so they're reliable.
- When fixing a bug, add a test that fails before the fix and passes after.
