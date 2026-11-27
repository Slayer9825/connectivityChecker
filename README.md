# Site Connectivity Checker

A small diagnostic tool that answers one question: **Can a connected device connect to required and recommended services / ports.**

## The problem

Connected devices are unable to use certain online functionality either some or all of the time. Useful for troubleshooting whether basic required ports are experiencing slow traffic, timing out or blocked.

- Change from Wi-Fi network to mobile / cellular with some ports potentially being blocked by default from carrier 
- A corporate firewall blocks the ports the device needs
- Guest Wi-Fi sits behind a captive portal (a login page) the device can't click through
- Latency is high enough that uploads time out. 

The script is intended to be run directly on the affected device.

## What it checks

| Check | What it tells you | Status |
|---|---|---|
| Port reachability | Can the network make outbound TCP connections on the ports we care about? | Done |
| Latency | Is the connection fast enough for uploads? | Done |

### Port reachability

The script tries a TCP connection to each of these ports on **portquiz.net**, a public server that listens on every TCP port so you can test which outbound ports a network allows:

| Port | Service | Why it's checked |
|---|---|---|
| 443 | HTTPS | Example of a port the device needs |
| 53 | DNS (TCP) | Example of a port the device needs |

Each port gets one of these statuses:

| Status | Meaning |
|---|---|
| Open | Connected normally |
| Open - Slow Response | Connected, but slower than the slow threshold (currently 3000 ms) |
| Blocked | The connection was actively refused (TCP reset), or a firewall on this computer stopped it |
| Timed Out | No reply within 5 seconds, usually a firewall silently dropping the traffic |
| Error | The test itself couldn't run, for example because a DNS lookup failed or there was no network |

This shows only whether the network lets traffic out on each port. It doesn't prove the service itself works (portquiz.net isn't a DNS server, for example), and it doesn't yet judge whether a port *should* be open.

## Example output

A real run on the demo machine:

```
Basic Connectivity Check
------------------------
[Open] Port 443       HTTPS: connected in 108 ms
[Open] Port 53        DNS (TCP): connected in 103 ms
[Open] Port 21        FTP: connected in 102 ms
[Open] Port 23        Telnet: connected in 101 ms
[Open] Port 5000      App/dev port: connected in 103 ms
[Blocked] Port 50111     Blocked Test Port: blocked by a firewall on this computer
       -> If the device needs Blocked Test Port, check the firewall or security software on this computer allows outbound TCP 50111.

Press Enter to exit...
```

Port 50111 is blocked by a local Windows Firewall rule in the above test example. Windows reports that as "access forbidden" (WinError 10013, a `PermissionError` in Python) rather than a refused connection.

## Running it

Requires Python 3.10+. No extra packages are needed.

```
python connectivity_checker.py
```

The report stays on screen until you press Enter, so it can also be run by double-clicking the file.


```
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Design principles

- **Standard library only**, so a customer's IT team can run it without installing anything
- **Plain-English output** that tells you what failed, what it means and what to ask IT
- **One check at a time**: each check is small, tested and committed on its own

## How this was built

This project was built with AI-assisted development (Claude Code). See [AI_WORKFLOW.md](AI_WORKFLOW.md) for how AI was used, where it got things wrong, and how results were checked.
