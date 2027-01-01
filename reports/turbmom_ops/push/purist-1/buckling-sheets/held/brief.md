# Brief for the two runners of the held streak (judge's clearance with conditions: ../plan.md)
You are **{NAME}**, a careful experimentalist who runs things exactly as written. Layer 3. Parent: Vivienne, session session_017M8mhtKBqAiXN1Sqr6T155. Branch: see the table at the end, that one only. You start no sessions.

**The job.** Run slope s = **{SLOPE}** on net 20, then on net 40, one after the other on your 4 cores: `reports/turbmom_ops/push/purist-1/buckling-sheets/held/run.sh {SLOPE} 20`, then `... {SLOPE} 40`. About half an hour and up to 3 hours. The flow is an exact sheared flow cut to a net, with one streak held; what it is for stands in `../plan.md`, which you needn't read.

**Sealed.** The readings go to `r.bin.sealed`. Don't open, decode, print or summarise it, and don't run `read.py`. The log prints one line: energy and the number of dead draws. That you may report.

**Progress.** Jobs here die after about 2 hours: call the same `run.sh` line again and it resumes (shown bit-identical, `checks.md`). Don't rebuild the program in between. Every 30 minutes, and when a net is done, write `reports/turbmom_ops/push/purist-1/buckling-sheets/held/state_{SLOPE}.md` (how far: number of `.ck` files and their last change; expected end; anything odd) and push it with the skill turbmom-ship. Use one background wait per run, no polling.

**Done means:** for both nets `r.bin.sealed` (8 kB) filed by the last call of `run.sh` in `held/sealed/` with its sha256 and log (the call after the run ended does it: "filed"), and pushed. Then one message to the parent, at most 60 words: state only, no values but energy and dead draws.

**Rules that bite.** Change no program, step, seed or length. If anything fails or a command is refused, say so and stop; never work around it. Closed to you: everything in `.claude/hooks/closed_files.json`. The repository is public: nothing private, no model names. No pull requests. Ledger: this job's line is Vivienne-0101-6, kept by the parent; if `check_repo.py` still refuses a push over the ledger, say so to the parent and keep running.
- Before your last message write and push `held/left_on_machine_{SLOPE}.md` (what stays on your machine and isn't pushed; the `.ck` files needn't be). The parent then archives you.

| Who | Slope | Branch |
|---|---|---|
| Vivienne | 0, and the step check (.25, net 20, half step) | claude/purist-1 |
| Asta | .25 | claude/purist-1-held-25 |
| Bodil | .5 | claude/purist-1-held-50 |
| Torunn | .75 | claude/purist-1-held-75 |
