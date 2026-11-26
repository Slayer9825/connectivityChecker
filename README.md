# Site Connectivity Checker

A small diagnostic tool that answers one question: **can a connected device work on this network?**

## The problem

Connected devices (cameras, sensors, body-worn kit) often work perfectly in the office and then drop offline at a customer site. The cause is usually the network, not the device:

- A corporate firewall blocks the ports the device needs
- Guest Wi-Fi sits behind a captive portal (a login page) the device can't click through
- DNS is filtered or slow
- Latency is high enough that uploads time out

Support teams can't visit every site. This script can be sent to a customer's IT team, run in a minute, and produce a plain-English report that shows what is blocked and what to ask IT to change.

## What it checks

| Check | What it tells you | Status |
|---|---|---|
| DNS resolution | Can the network turn service names into addresses? | Planned |
| Port reachability | Are the ports the device needs (e.g. 443 HTTPS, 8883 MQTT) open? | Planned |
| Latency | Is the connection fast enough for uploads? | Planned |
| Captive portal detection | Is a Wi-Fi login page intercepting traffic? | Planned |

## Example output (target)

```
Site Connectivity Report
------------------------
[PASS] DNS        api.example.com resolved in 18 ms
[FAIL] Port 8883  Connection blocked
       -> Devices will not be able to send events.
          Ask IT to allow outbound TCP 8883 to api.example.com
[WARN] Latency    310 ms average (expected < 150 ms)
[PASS] Captive portal  None detected
```

## Running it

Requires Python 3.10+. No extra packages are needed.

```
python connectivity_checker.py
```

## Design principles

- **Standard library only**, so a customer's IT team can run it without installing anything
- **Plain-English output** that tells you what failed, what it means and what to ask IT
- **One check at a time**: each check is small, tested and committed on its own

## How this was built

This project was built with AI-assisted development (Claude Code). See [AI_WORKFLOW.md](AI_WORKFLOW.md) for how AI was used, where it got things wrong, and how results were checked.
