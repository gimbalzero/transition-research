---
name: turbmom-scored-run
description: Launch, watch and close a scored run on the 1-D benchmark (rows solved once, for the record). Coordinator only. Use when a judge has cleared a version, test version or yardstick for scoring.
---
# A scored run

Rules: `reports/turbmom_ops/b1d/SPEC.md` section 9. A row is scored once per version. If anything below doesn't hold, don't start.

**Before**
1. A stored judge report says `FROZEN` or `FROZEN WITH LIMITS` for this exact commit, and its limits are in the launch page.
2. The launch page lists every family of rows, each with a run, a reason or a named next step; the predictions; the stopping rule; which copy counts if two run.
3. A clean checkout of its own at that commit, used for nothing else. The final-check rows are not in the plan.
4. The dry step first: `python tools/b1d_run_rows.py plan ...` with the arguments of the launch page. Count the rows against the page.

**Start**
5. Write the permission file, outside every checkout: `~/.b1d_scored_run.json`, or another path named by `B1D_SCORED_RUN`:
   `{"repo": "<checkout>", "commit": "<full sha>", "models": ["<as the runner names them>"], "out": "<output directory>"}`. It must match exactly.
6. Start with the frozen command copied from the page, never retyped, through `tools/run_resumable.sh` or the runner's own saved solves. Keep a background watch.
7. Save sealed progress at least every 30 minutes, unopened.

**After**
8. Delete the permission file. Check that every planned row has one result or a status ("not run", "cannot run" and "unconverged" differ).
9. Score with the frozen script only. Publish once; a published page is corrected only in the README beside it. No score in a commit title.
10. Judge AUDIT (`turbmom-call-judge`), then tell the owner: score, what failed, what wasn't run.

A result that looks wrong is not a reason to solve again: record it, find the cause off the rows, and take it to the judge.
