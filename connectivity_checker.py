"""Site Connectivity Checker.

Checks whether a network allows a connected device to work, and prints a
plain-English report a customer or their IT team can act on.

Checks are added one at a time. See README.md for the plan.

For the sake of this example, we are specifying a few common ports and pretending that these are required for connectivity.
I have also added some ports that should not normally be open for demonstration purposes.  

The following ports are being checked as part of the check:

Port 443
Port 53
Port 21
Port 23
Port 5000
Port 50111 (blocked by a local Windows Firewall rule, to demonstrate a blocked port)

The report shows whether each port is reachable. It doesn't yet judge
whether a port should be open.

All ports are tested against portquiz.net, a public server that listens on
every TCP port so you can test which outbound ports a network allows.

"""

#Importing required libraries.

import socket # Network socket library, used to open TCP connections to a port on a host.
import time # Time library to measure the time taken to connect to a port.
from dataclasses import dataclass # Dataclass library to create a class to hold the results of the connectivity check.

# Status values a check can return.

Open = "Open"
Open_Slow = "Open - Slow Response" # Port open but response is slow, may warrant further investigation.
Blocked = "Blocked"
Timed_Out = "Timed Out"
Error = "Error"  # the test itself couldn't run, e.g. DNS lookup failed

# Port check settings.
TEST_HOST = "portquiz.net"
TIMEOUT_SECONDS = 5  # give up on a port after this long
SLOW_THRESHOLD_MS = 110  # connections slower than this are "Open - Slow Response". Manually set to 110ms to demonstrate the slow response status, as portquiz.net is usually very fast.

# Ports to check, and what each one is for. { 443: "HTTPS", ... }
PORTS = {
    443: "HTTPS",
    53: "DNS (TCP)",
    21: "FTP",
    23: "Telnet",
    5000: "App/dev port",
    50111: "Blocked Test Port", #Manually blocked port for demonstration purposes
}

@dataclass
class CheckResult:
    """

    Dataclass result showing results of the connectivity check.  
    
    """

    name: str  # e.g. "DNS" or "Port 443"
    status: str  # Open, Open - Slow Response, Blocked, Timed Out, Error
    detail: str  # short description of what was found
    advice: str = ""  # Required action


def check_port(
    host: str, port: int, service: str, timeout: float = TIMEOUT_SECONDS
) -> CheckResult:
    """Try to open a TCP connection to host:port and report what happened."""
    name = f"Port {port}"
    blocked_advice = f"If the device needs {service}, ensure outbound TCP {port} is allowed."

    start = time.perf_counter()  # a high-precision clock, like performance.now() in JS
    try:
        # Does the DNS lookup and the TCP handshake (SYN, SYN-ACK, ACK).
        # 'with' closes the connection again when the block ends.
        with socket.create_connection((host, port), timeout=timeout):
            elapsed_ms = (time.perf_counter() - start) * 1000
    except ConnectionRefusedError:
        # The other end replied with a TCP reset (RST): actively rejected.
        return CheckResult(name, Blocked, f"{service}: connection refused", blocked_advice)
    except TimeoutError:
        # No reply at all: usually a firewall silently dropping the traffic.
        return CheckResult(
            name,
            Timed_Out,
            f"{service}: no response within {timeout} s",
            blocked_advice + " A firewall may be silently dropping it.",
        )
#    except PermissionError:
#        # Adding catch for windows specific error, as it blocks the connection before leaving the device due to manual firewall rule.
#        return CheckResult(
#            name,
#            Blocked,
#            f"{service}: blocked by a firewall on this computer",
#            f"If the device needs {service}, check the firewall or security software "
#            f"on this computer allows outbound TCP {port}.",
#        )

    except socket.gaierror:
        # The hostname couldn't be looked up, so no connection was attempted.
        return CheckResult(
            name,
            Error,
            f"Could not look up {host}",
            "Check that DNS works on this network, then run the check again.",
        )
    except OSError as error:
        # Any other network problem, e.g. no route to the internet.
        return CheckResult(
            name,
            Error,
            f"{service}: network error ({error})",
            "Check that this computer is connected to the network, then run the check again.",
        )

    if elapsed_ms > SLOW_THRESHOLD_MS:
        return CheckResult(
            name,
            Open_Slow,
            f"{service}: connected in {elapsed_ms:.0f} ms",
            f"Connections slower than {SLOW_THRESHOLD_MS} ms may cause uploads to time out.",
        )
    return CheckResult(name, Open, f"{service}: connected in {elapsed_ms:.0f} ms")


def run_checks() -> list[CheckResult]:


    """Run every check and collect the results.

    Each new check is a function that returns a CheckResult (or a list of
    them), called from here.
    """
    results: list[CheckResult] = []

    # .items() gives (key, value) pairs, like Object.entries() in JS.
    for port, service in PORTS.items():
        results.append(check_port(TEST_HOST, port, service))

    return results
    


def print_report(results: list[CheckResult]) -> None:
    """Print the results as a readable report."""
    print("Basic Connectivity Check")
    print("------------------------")

    if not results:
        print("No checks have been added yet.")
        return

    for result in results:
        print(f"[{result.status}] {result.name:<14} {result.detail}")
        if result.advice:
            print(f"       -> {result.advice}")


def main() -> None:
    results = run_checks()
    print_report(results)

    # Wait for Enter before exiting, so the report stays on screen when the
    # script is opened by double-clicking (otherwise the window closes at once).
    input("\nPress Enter to exit...")


# This block runs only when the file is run directly (python connectivity_checker.py),
# not when it's imported by the tests.
if __name__ == "__main__":
    main()
