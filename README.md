# Site Connectivity Checker

A small diagnostic tool that answers one question: **Can a connected device connect to required and recommended services / ports.**

## The problem

Connected devices (cameras, sensors, body-worn kit) often work perfectly in the office and then drop offline at a customer site. The cause is usually the network, not the device:

- A corporate firewall blocks the ports the device needs
- Guest Wi-Fi sits behind a captive portal (a login page) the device can't click through
- DNS is filtered or slow
- Latency is high enough that uploads time out

Support teams can't visit every site. This script can be sent to a customer's IT team, run in a minute, and produce a plain-English report that shows what is blocked and what to ask IT to change.

Edge cases this may not effectively account for include: 

Large premises with several extenders where connectivity / packet loss is not constant. 
Where device may swap to cellular connectivity rather than wi-fi. 

## What it checks

| Check | What it tells you | Status |
|---|---|---|
| DNS resolution | Can the network turn service names into addresses? | Planned |
| Port reachability | Can the network make outbound TCP connections on the ports we care about? | Done |
| Latency | Is the connection fast enough for uploads? | Planned |
| Captive portal detection | Is a Wi-Fi login page intercepting traffic? | Planned |

### Port reachability

The script tries a TCP connection to each of these ports on **portquiz.net**, a public server that listens on every TCP port so you can test which outbound ports a network allows:

| Port | Service | Why it's checked |
|---|---|---|
| 443 | HTTPS | Example of a port the device needs |
| 53 | DNS (TCP) | Example of a port the device needs |
| 21 | FTP | Demonstration: should not normally be needed |
| 23 | Telnet | Demonstration: should not normally be needed |
| 5000 | App/dev port | Demonstration: common app/development port |
| 50111 | Blocked Test Port | Demonstration: blocked by an outbound Windows Firewall rule on the demo machine (on any other machine it shows as Open) |

Each port gets one of these statuses:

| Status | Meaning |
|---|---|
| Open | Connected normally |
| Open - Slow Response | Connected, but slower than the slow threshold (currently 400 ms) |
| Blocked | The connection was actively refused (TCP reset), or a firewall on this computer stopped it |
| Timed Out | No reply within 5 seconds, usually a firewall silently dropping the traffic |
| Error | The test itself couldn't run, for example because a DNS lookup failed or there was no network |

The slow threshold is 400 ms. portquiz.net usually connects in about 100–180 ms, so on a normal connection every reachable port shows as Open. "Open - Slow Response" appears only on a slow or congested network.

This shows only whether the network lets traffic out on each port. It doesn't prove the service itself works (portquiz.net isn't a DNS server, for example), and it doesn't yet judge whether a port *should* be open.

## Example output

A real run on the demo machine:

```
Basic Connectivity Check
------------------------
[Open] Port 443       HTTPS: connected in 109 ms
[Open] Port 53        DNS (TCP): connected in 103 ms
[Open] Port 21        FTP: connected in 124 ms
[Open] Port 23        Telnet: connected in 102 ms
[Open] Port 5000      App/dev port: connected in 102 ms
[Blocked] Port 50111     Blocked Test Port: blocked by a firewall on this computer
       -> If the device needs Blocked Test Port, check the firewall or security software on this computer allows outbound TCP 50111.

Press Enter to exit...
```

Port 50111 is blocked by a local Windows Firewall rule. Windows reports that as "access forbidden" (WinError 10013, a `PermissionError` in Python) rather than a refused connection, so the script catches `PermissionError` separately and reports it as `Blocked`, with advice that points to the firewall on this computer.

## Running it

Requires Python 3.10+. No extra packages are needed.

```
python connectivity_checker.py
```

The report stays on screen until you press Enter, so it can also be run by double-clicking the file.

There are no automated tests. Changes are checked by running the script and comparing the report against known conditions, such as the firewall-blocked port 50111. The slow and timeout results are tested with [Clumsy](https://jagt.github.io/clumsy/), a Windows tool that adds lag or drops packets, to simulate a poor network.

## Design principles

- **Standard library only**, so a customer's IT team can run it without installing anything
- **Plain-English output** that tells you what failed, what it means and what to ask IT
- **One check at a time**: each check is small and committed on its own

## How this was built

This project was built with AI-assisted development (Claude Code). See [AI_WORKFLOW.md](AI_WORKFLOW.md) for how AI was used, where it got things wrong, and how results were checked.
