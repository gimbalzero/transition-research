---
name: turbmom-call-judge
description: Brief a fresh judge (or referee) in the turbmom project, store the report word for word, and act on it. Use before a plan is run, after a derivation or result is written, and for any claim that will steer work or reach the owner.
---
# Call a judge

**Who may call:** the coordinator, and a lead for the work of their people, never for their own idea. Only the coordinator calls the referee.

1. **Search our own work first**, for a plan, an idea or a "no form survives": at least three wordings in `reports/turbmom_results/`, `turbmom_derivations.md` and
   `discriminator/assumptions.md`, `python tools/tried.py <words>` (`turbmom-librarian` can do it). The words and the hits go into the item. No hits list, no judge.
2. **Commit and push the item.** Check that the commit and the file exist. Give the judge a worktree at that exact commit (`git worktree add --detach <scratch>/<name> <sha>`).
3. **Start `turbmom-judge`**, always a new one, on the model its definition names, with a new name (none in any lead's roster) and no character; the name and the item go in the call's `description`. The prompt holds:
   - name; `MODE: DERIVATION | GATE | AUDIT`; the item (DNN, RNN, or a short name you choose for a plan, e.g. `v2 fit plan`), to be repeated in the report's first line; the commit; the worktree path; the python to use;
   - the file to write the report to;
   - which files to read;
   - the claims, numbered, in the words you want to use (for a plan: what it says a pass and a failure will mean);
   - what to rule on, as open questions;
   - files closed to this judge: always the sealed, vault and final-check files; the scores unless the item is a score. "No outcome is preferred."

   It never holds what you hope for, what the result looked like to you, or what an earlier judge said (unless it is a second reading). How to work and the report
   format are in the agent's definition: don't repeat them.
4. **Store the report** before acting on it. The prompt names a new file in the scratch directory; the judge writes the full report there and ends with it. Copy that file, unchanged, to
   `reports/turbmom_ops/judge/<item>_<mode>.md` (`<mode>` in small letters; a second reading ends in `_2`) and check that its first line names the item and that it agrees with the answer you got.
   Never take a report out of a session log (`AGENTS.md`, safety stops). A reply goes below the report in another file, never into it.
5. **Act on it.** Copy the limits and the safe wording into the page. Drop what was not upheld everywhere it was said, the owner included. Tell the author what
   changes. Don't argue a verdict away: new evidence goes to a new judge, at most two gate rounds per plan.
6. Add the judge to the roster, ship (`turbmom-ship`), and remove the worktree if it is clean.
