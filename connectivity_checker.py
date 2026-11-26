"""Site Connectivity Checker.

Checks whether a network allows a connected device to work, and prints a
plain-English report a customer or their IT team can act on.

Checks are added one at a time. See README.md for the plan.
"""

from dataclasses import dataclass

# Status values a check can return.
PASS = "PASS"
WARN = "WARN"
FAIL = "FAIL"


@dataclass
class CheckResult:
    """The outcome of one check.

    A dataclass is a class that mainly holds data. It's roughly like a
    JavaScript object with fixed, named fields: { name, status, detail, advice }.
    """

    name: str  # e.g. "DNS" or "Port 443"
    status: str  # PASS, WARN or FAIL
    detail: str  # short description of what was found
    advice: str = ""  # what to ask IT to change (for WARN and FAIL)


def run_checks() -> list[CheckResult]:
    """Run every check and collect the results.

    Each new check is a function that returns a CheckResult (or a list of
    them), called from here.
    """
    results: list[CheckResult] = []
    # Checks will be added here, e.g.:
    # results.append(check_dns("example.com"))
    return results


def print_report(results: list[CheckResult]) -> None:
    """Print the results as a readable report."""
    print("Site Connectivity Report")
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


# This block runs only when the file is run directly (python connectivity_checker.py),
# not when it's imported by the tests.
if __name__ == "__main__":
    main()
