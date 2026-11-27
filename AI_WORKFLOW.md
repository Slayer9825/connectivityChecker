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
| 2026-11-26 | Project setup | Created the README, CLAUDE.md, this file, .gitignore and a starting script structure. While checking the environment, it found that Python wasn't installed (only the Windows Store shortcut was present). | *(my review notes)* | *(e.g. ran the stub after installing Python)* |
| 2026-11-27 | Port reachability check | Suggested extra ports, chose portquiz.net as the test target (checked it answered on each port first), and wrote `check_port()` plus 5 tests that use localhost and fakes. | I replaced its PASS/WARN/FAIL statuses with my own (Open, Open - Slow Response, Blocked, Timed Out), changed the ports, timeout and slow threshold, and reworded the advice. It added an `Error` status for when the test itself can't run. *(add your own notes)* | Ran the script after installing Python. Added an outbound firewall rule for port 50111 to test a known-blocked port. |
| 2026-11-27 | Pre-demo review | Reviewed code and docs together. Found that the firewall-blocked port 50111 shows `Error` instead of `Blocked`: Windows reports it as WinError 10013, which the code doesn't handle. It also found that a code comment wrongly called `socket` a WebSocket library, and that the docs were out of date. | Docs updated to match the code. Added an `except PermissionError` branch so a local firewall block is reported as `Blocked` with firewall advice. | Before the fix, a real run printed `[Error] ... WinError 10013` for 50111. After it, the same run printed `[Blocked] ... blocked by a firewall on this computer`. |

## Lessons learned

*(Patterns I noticed about when the agent is reliable and when it isn't.)*
