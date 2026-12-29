---
name: turbmom-make-skill
description: Turn something just solved, or done by hand a second time, into a skill, an agent definition or a hook, and test it before it is kept. Use after a bug or method took more than one try to work out, when you notice you are repeating instructions, and at the end of a piece of work.
---
# From a solved problem to something we keep

**When.** (a) A problem took more than one attempt, or cost hours once, and will come back. (b) You typed the same steps or the same role for the second time. (c) A rule was broken
although it was written down. If none holds, write nothing.

**Where it goes.** Choose the smallest:
| It is | Put it in |
|---|---|
| an error message with its fix | one row in `turbmom-troubleshooting` |
| a fact or limit that always holds | one line in `lessons.md` or `AGENTS.md` |
| steps someone follows | a skill; exact commands go in a script inside its folder |
| a role with its own limits | an agent definition in `.claude/agents/` |
| a rule people forget although they know it | a hook or a check in `tools/check_repo.py` (tools lead) |

First search the existing skills, agents and lessons. Improving one beats adding one. When a lesson moves into a skill, cut it from `lessons.md`: one place only.

**Write it.** Folder `.claude/skills/turbmom-<verb>/SKILL.md`, under 500 words. The description says what it does and *when to use it*: that sentence is all
others see before they load it. Only what a good colleague wouldn't know: commands that ran, traps that bit, the check that shows it worked. Link, don't copy.
No scores, no closed content, no model versions, nothing private. Then:
`ln -s ../../.claude/skills/<name> .agents/skills/<name>`, `python tools/sync_agents.py`, `python tools/check_agent_setup.py`, and one row in the table of `AGENTS.md`.

**Test it before it is kept.** Give a fresh agent the skill and a real or replayed task, not your explanation. It must finish using only the skill. What it had to
guess, you add; what it didn't need, you cut. Record one line in `reports/turbmom_ops/skill_log.md`: date, name, the problem it came from, the test, the outcome.
Hide the answer in a replayed task: use a checkout from before the lesson was written, or a new case of the same kind.
Failed twice: drop it and leave the lesson as one line.

**An edit to an existing skill** needs a trial only if it changes what someone does. **A hook or check** goes to the tools lead as one paragraph: the event, what it does, what it
must never block. Agent definitions are listed under "Agents" in `AGENTS.md`, skills in the table.

**Keep the set small.** At each milestone the toolsmith reads the log: a skill nobody has loaded since the last one is merged into another or removed.
