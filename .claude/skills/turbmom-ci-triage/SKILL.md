---
name: turbmom-ci-triage
description: See what is red on GitHub CI for the turbmom repository, find the cause and decide what to do. Use when a CI run fails, before a merge to main, at each heartbeat, and before a push that would cancel a running one.
---
# What is red, and why

`.claude/skills/turbmom-ci-triage/ci.sh` shows main, what is still running, the open nightly issue and the recent runs; with a run's ID, its unfinished and failed
jobs, the lines that say why, and the command for the fresh output of scripts that differed. How CI is built: `reports/turbmom_ops/ci.md`. First look whether the
failure is already fixed on another lead's branch.

**Write down which failures you expect before the run ends.** One you didn't predict is the news; don't assume it is a known one.

| What you see | Usually | Do |
|---|---|---|
| A log differs only in the last digits | processor class: one green run checks each script on one class only | replay on both (`NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell`); a class log only if the state is the same |
| "converged" or "settled" changes between machines | the solve never settled | that is the finding: print no value for it, keep comparing the status |
| A resume or kill test ends before the kill | the runner was faster than the timer | kill after a counted solve, not by the clock; keep the pass condition |
| A test fails in the last digit on `==` | two code paths or two processors | relative 1e-12, with the reason written; `==` only within one process (ci.md) |
| Passes here, fails there, lines missing | output lost at a kill, or `PYTHONUNBUFFERED` set here | flush before `os._exit`; try with the variable unset |
| `inputs` in the integrity job | a script's input changed after its log | regenerate the log from a fresh run |
| Import test | the script needs a branch that isn't merged | merge that first |
| `cancelled` | a newer push on that branch | not a failure; look at the newer run |
| `tests-turbmom` | a real test | fix the cause |

**Never** skip, disable or loosen a test, widen a tolerance to get green, or push an empty commit to start a run. A red gate on `main` is fixed before anything
else is merged. A comparison may change only with its reason written on the page, and by a judge when a claim rests on it.
