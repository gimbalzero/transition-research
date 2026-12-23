---
name: turbmom-brief-colleague
description: Write the brief for a new session or subagent in the turbmom project - introduction, one job, what is closed, branch, reporting. Use before every create_session and every Agent call that isn't fully described by an agent definition.
---
# Brief a colleague

**First ask whether a definition exists** (`.claude/agents/`, table in `AGENTS.md`). If it does, use it and send only what is new: name, item, commit, closed
files. If you write the same role a second time by hand, it should be a definition: `turbmom-make-skill`.

**Subagent or session?** A subagent for reading, judging or a few minutes of computing. A session for its own machine, long solves or a separable build.

**The brief, in this order**
1. **Introduction** from `reports/turbmom_ops/roster.md`: name (never used before; look at every lead's roster), task, field, how they think, what they look at first.
   Judges, referees and examiners: name and neutral role only. Seeders and growers: nothing their role says they may not know.
2. **The one job**, and why it matters.
3. **Known**, with numbers and files. **Open.** Say that disagreement is wanted.
4. **Done means:** the file, log or answer that ends it.
5. **Closed files** for this job, by group (`.claude/hooks/closed_files.json` once it is on your branch). Clearance only from the coordinator's list.
6. **Rules that bite here**, only those: row guard on every wall-flow solve, line before numbers, two resolutions, count of formulas tried.
7. **When to report,** to whom, half a page: what changed, what failed, what was assumed, what wasn't checked.

**A session also gets:** its layer and its parent's session ID; its branch, set as `outcome_branch`; the exact model ID for sessions below it; "the coordinator
decides for you, nobody waits for the owner"; ship at least every 30 minutes (`turbmom-ship`); long runs through `tools/run_resumable.sh`; the skills it needs, by name.
Pass the exact model ID and confirm `last_served_model` after its first turn.

**A subagent also gets:** its own directory (`mktemp -d`), delete nothing else, commit nothing, unless its definition says so already.

Then add the colleague to the roster.
