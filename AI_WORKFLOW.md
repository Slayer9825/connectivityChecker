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

## Lessons learned

*(Patterns I noticed about when the agent is reliable and when it isn't.)*
