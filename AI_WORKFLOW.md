# AI workflow log

How I used AI (Claude Code in VS Code) to build this project: what I asked for, what it got right, what it got wrong, and how I checked.

## How I work with the agent

1. **Context first.** `CLAUDE.md` gives the agent the project's goals and rules, so I don't repeat them every time.
2. **Plan before code.** I ask for an approach, push back on it, then let it write code.
3. **Small steps.** One check at a time: build, run, review the diff, commit.
4. **Verify, don't trust.** I test each check against known conditions (for example, a port I know is closed) to confirm the result is real.
5. **Understand before committing.** If I can't explain a line, I ask the agent to explain it or simplify it.

## Log

Add an entry whenever the AI saves time, teaches me something, or gets something wrong.

| Date | Task | What the AI did | What was wrong / what I changed | How I verified |
|---|---|---|---|---|
| 2026-11-26 | Project setup | Created the README, CLAUDE.md, this file, .gitignore and a starting script structure. While checking the environment, it found that Python wasn't installed (only the Windows Store shortcut was present). | I installed Python 3.13 myself, since the agent can't install software on my machine. I kept the overall structure (`CheckResult`, `run_checks()`, `print_report()`), but rewrote the README to describe the problem in my own words. | |
| 2026-11-27 | Port reachability check | Suggested extra ports, chose portquiz.net as the test target (checked it answered on each port first), and wrote `check_port()`. No tests from this step are in the repo. | I replaced its PASS/WARN/FAIL statuses with my own (Open, Open - Slow Response, Blocked, Timed Out), changed the ports, timeout and slow threshold, and reworded the advice. It added an `Error` status for when the test itself can't run. | Added an outbound firewall rule for port 50111 to test a known-blocked port. |
| 2026-11-27 | Pre-demo review | Reviewed code and docs together. Found that the firewall-blocked port 50111 shows `Error` instead of `Blocked`: Windows reports it as WinError 10013, which the code doesn't handle. It also found that a code comment wrongly called `socket` a WebSocket library, and that the docs were out of date. | Docs updated to match the code. Added an `except PermissionError` branch so a local firewall block is reported as `Blocked` with firewall advice. | Before the fix, a real run printed `[Error] ... WinError 10013` for 50111. After it, the same run printed `[Blocked] ... blocked by a firewall on this computer`. |
| 2026-11-27 | Threshold and docs update | I deliberately commented out the `except PermissionError` branch, so the raw Windows error (WinError 10013) would show, and lowered `SLOW_THRESHOLD_MS` to 110 ms so the slow status would appear in a demo (commit `ed1307e`). A review in a separate session then found the docs no longer matched: they described the firewall branch as active, a 3000 ms threshold and 5 tests. Claude updated README.md, CLAUDE.md and this log to match the code. | I deliberately commented out the `except PermissionError` branch, so the raw Windows error (WinError 10013) would show, and lowered `SLOW_THRESHOLD_MS` to 110 ms so the slow status would appear as part of my testing. Later on I added the firewall catch back in, as the information presented from the general Windows error was not particularly helpful. | A real run printed `[Error] ... WinError 10013` for 50111 and `[Open - Slow Response]` for 443 at 115 ms, matching the updated docs. |
| 2026-11-30 | Final pre-interview check | I re-enabled the `except PermissionError` branch. Claude reviewed the local files and found that the `Timed_Out` status had been accidentally deleted from the timeout branch. Python didn't raise an error; every field shifted one place, so the status showed the detail text and the advice was empty. It restored the line and updated README.md, CLAUDE.md and this log to match the re-enabled firewall branch. | Re-enabled the firewall exception catch after reviewing the use case and wording. | Forced a timeout with an unreachable address (`10.255.255.1`). Before the fix it returned `status='HTTPS: no response within 2 s'`, and after it `status='Timed Out'`. A full run printed `[Blocked] ... blocked by a firewall on this computer` for 50111. |

## Lessons learned

- **An agent's summary isn't proof.** It reported writing tests that were never on disk. I now check `git status` and the files themselves, not the chat.
- **Docs drift with every small change.** Three separate reviews found the README out of date. Code and docs now change in the same commit.
- **I can't trust a status I've never triggered.** Each one is checked against a known condition: a firewall rule for Blocked, an unreachable address for Timed Out, Clumsy for Slow.
- **AI is strongest as a reviewer.** It reliably caught inconsistencies across files (docs vs code, a wrong comment). It was weakest on things it couldn't see, like my machine's firewall and PATH.
