---
name: turbmom-brief-colleague
description: Write the brief for a new session or subagent in the turbmom project - introduction, one job, what is closed, branch, reporting. Use before every create_session and every Agent call that isn't fully described by an agent definition.
---
# Brief a colleague

**First ask whether a definition exists** (`.claude/agents/`, list in `AGENTS.md`). If it does, use it and send only parts 1 to 5 and 8 below; how to work and how to report are
in the definition. A definition newer than your session's checkout can't be called yet: start a general agent and have it read the file first.
**Then search our own files** for the subject (data READMEs, `papers.md`, ideas, results): it changes what you write under "Known". If you write the same role a second time by hand, it should be a definition: `turbmom-make-skill`.

**Subagent or session?** A subagent for reading, judging or a few minutes of computing. A session for its own machine, long solves or a separable build.

**The brief, in this order**
1. **Introduction** from `reports/turbmom_ops/roster.md`: name (never used before: check `git show origin/<branch>:reports/turbmom_ops/roster.md` for `claude/lead-direction`,
   `claude/lead-tools`, `claude/idea-round-1` and the coordinator's branch), task, field, how they think, what they look at first.
   Judges, referees and examiners: name and neutral role only. Seeders and growers: nothing their role says they may not know.
2. **The one job**, and why it matters.
3. **Known**, with numbers and files. **Open.** A page you cite may hold results this colleague shouldn't see: name the section, or copy the facts. Say that disagreement is wanted.
4. **Done means:** the file, log or answer that ends it.
5. **Closed files** for this job, by group: final check, stationary shear, sealed and vault, scores. The paths are in `.claude/hooks/closed_files.json`, who may be cleared is
   in the README beside it. Default: all closed.
6. **Rules that bite here**, only those: row guard on every wall-flow solve, line before numbers, two resolutions, count of formulas tried.
7. **When to report,** to whom, half a page: what changed, what failed, what was assumed, what wasn't checked. Ask for what was done, never for
   a transcript, thinking or context (`AGENTS.md`, safety stops).
8. **The last job is always the ledger:** search it before starting (`python tools/tried.py <words>`), and at the end add or update the line in `reports/turbmom_ops/tried/ideas.jsonl`, or, without write access, end the report with
   "Ledger:" and the line. You enter that line before the work counts as done. A blind job (second coder, exam, seeder) isn't sent to the ledger to read, only asked for its closing line.

**A session also gets:** its layer and its parent's session ID; its branch, set as `outcome_branch`; the exact model ID for sessions below it; "the coordinator
decides for you, nobody waits for the owner"; ship at least every 30 minutes (`turbmom-ship`); long runs through `tools/run_resumable.sh`; the skills it needs, by name.
Pass the exact model ID and confirm `last_served_model` after its first turn.

**A subagent also gets:** its own directory (`mktemp -d`), delete nothing else, commit nothing, unless its definition says so already.

Then add the colleague to the roster.
