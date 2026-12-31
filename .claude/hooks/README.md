# The project's hooks

Four small scripts the app runs by itself (`.claude/settings.json`; approved by the owner, 2026-12-23; the fourth on 2026-12-31). They prevent accidents, not intent. **A broken or
slow hook lets the call through** and says so; nothing here may stop everybody.

| Hook | When | What |
|---|---|---|
| `closed_files.py` | Read, Grep, Glob, Bash | refuses to open a file on [closed_files.json](closed_files.json) unless the session is cleared for its group |
| `before_push.py` | Bash with `git push` | `tools/check_repo.py` must pass in the checkout being pushed (`cd` and `git -C` followed); not again for a state that has just passed |
| `session_start.py` | session start | installs missing pinned packages (cloud only), prints [map.md](../../reports/turbmom_ops/map.md) and where the roster is; first the date, how long the project has run, and the ledger of everything tried |
| `subagent_start.py` | subagent start | the same line on date, length and ledger, for every subagent but the seeder, who works without it on purpose |

**Turn all off:** `touch .claude/hooks.off` in the project, or start with `TURBMOM_HOOKS_OFF=1`. Neither is ever committed. Say so to your lead, and
delete the file afterwards; the next session start says that the hooks are off.

**Clearance.** Whoever starts the session decides, and has this written in its checkout: `.claude/clearance.local.json`, never committed, gone with the machine.
```
{"groups": ["scores"], "by": "Ada", "why": "audit of run 3"}
```
Reasons for each group are in the list. A session doesn't clear itself, with one exception: the coordinator writes their own file. A lead writes the file for
their people from this table, never beyond it.

| Group | Cleared (coordinator, 2026-12-23) |
|---|---|
| `scores` | the coordinator; the leads of direction and of tools; the colleague on the SSG/LRR-omega model |
| `stationary-shear` | the colleague on our own simulation code, for its check 5 only |
| `final-check`, `sealed` | nobody. The coordinator writes this one, for one run, when a judged plan allows it |

Everybody else has none: the lead of ideas, all growers and examiners, and everyone who builds or tests a law or the test bench. Names: [roster](../../reports/turbmom_ops/roster.md).

**What `closed_files.py` can't see**
- Bash is matched by the paths written in the command. A script that opens a closed file itself is not seen, which is why replays, tests and CI work; nor is a path
  built in a variable, or `git diff`, `git show` and `git log -p` without a path or with a whole folder. In a script typed into the command (`python - <<E`), only
  lines that open or read something are looked at.
- A broad search (`Grep` with content, `grep -r`, `rg`, `git grep`) over a wider folder is refused only when a line of a closed
  file would be printed; file names alone are fine. A search pointed at a closed file or folder is always refused.
- Copies of closed content elsewhere (audits, RESTART, the README bar) are not on the list.
- **A clearance holds for the session and all its subagents,** growers alike; the hook doesn't help there. In a cleared session, whoever builds or tests a law is
  told in the brief not to open that group.
- Commands that only name a file (`ls`, `git add`, `git log --stat`) pass, and so does writing.

**What `before_push.py` can't see:** in `git commit ... && git push` it runs before the commit. A push from inside a script is not checked.

Tests: `tests/test_hooks.py`. Tried in a real session: [trial.md](trial.md).
