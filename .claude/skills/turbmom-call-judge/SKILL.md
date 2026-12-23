---
name: turbmom-call-judge
description: Brief a fresh judge (or referee) in the turbmom project, store the report word for word, and act on it. Use before a plan is run, after a derivation or result is written, and for any claim that will steer work or reach the owner.
---
# Call a judge

**Who may call:** the coordinator, and a lead for the work of their people, never for their own idea. Only the coordinator calls the referee.

1. **Commit and push the item first.** Give the judge a worktree at that exact commit (`git worktree add --detach <scratch>/<name> <sha>`).
2. **Start `turbmom-judge`**, always a new one, with a new name from the roster and no character. The prompt holds:
   - name; `MODE: DERIVATION | GATE | AUDIT`; the item; the commit; the worktree path; the python to use;
   - which files to read;
   - the claims, numbered, in the words you want to use;
   - what to rule on, as open questions;
   - files closed to this judge. "No outcome is preferred."

   It never holds what you hope for, what the result looked like to you, or what an earlier judge said (unless it is a second reading). How to work and the report
   format are in the agent's definition: don't repeat them.
3. **Store the report** before acting on it:
   `python .claude/skills/turbmom-call-judge/store_report.py reports/turbmom_ops/judge/<item>_<mode>.md <subagents dir>/agent-<id>.jsonl "JUDGE REPORT" "<item>"`.
   The transcripts are in `~/.claude/projects/<project>/<session>/subagents/`. A reply goes below the report in another file, never into it.
4. **Act on it.** Copy the limits and the safe wording into the page. Drop what was not upheld everywhere it was said, the owner included. Tell the author what
   changes. Don't argue a verdict away: new evidence goes to a new judge, at most two gate rounds per plan.
5. Add the judge to the roster, ship (`turbmom-ship`), and remove the worktree if it is clean.
