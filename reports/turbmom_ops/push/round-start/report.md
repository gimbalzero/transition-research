# An ordinary round start in shear: impossible averages without the cap, none found with it (Torhild, 27 December 2026)
**Status: exploration, PROVISIONAL, one hand, one net family, unjudged.** Plan and lines: [plan.md](plan.md), pushed before any sheared run. Reading: `run/logs/read.log`.

**Words, by the lines fixed beforehand**
- **No cap:** "Without cap the form gives impossible averages also from a round start in shear, on this net." Met at S tau0 = 1.5, 3 and 6 (S = 1, 2, 4).
- **With 1c's cap:** "With the cap none found." No proof.

L: lowest eigenvalue of any average over the start's total (one of k, -k each). Finest: 1330 waves, 64 ages, 2 tau0.

| S | L, no cap | error d | when, t/tau0 (first below -.001) | wave | L, with cap (d) | 1c without cap, no line |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | never | | 0 (0) | 0 |
| 1 | **-.0019** | .00001 | .81 (.72) | (1,-1,1) | 0 (0) | -.0024 (.72) |
| 2 | **-.0062** | .0003 | 1.28 (.56) | (1,1,1) | -3e-11 (3e-7) | -.0072 (.56) |
| 4 | **-.0193** | .0007 | .81 (.44) | (1,1,1) | -2e-6 (.0011) | -.0203 (.47) |

**Size.** At the start one energised wave holds .038 of the total in each direction. So the worst average is 5, 16 and 50% of that below zero. It happens in the energised waves themselves, within one lifetime. The same wave and sign come out at W 3, 4 and 5 and with either treatment beyond the net (W 3's wave isn't printed, only its L).

**How often the cap acts** (no line):
| S | waves in which it ever acts | times at which it acts somewhere | of all waves and pairs of times |
|---|---|---|---|
| 0 | 7% | 100% | .7% |
| 1 | 29% | 100% | 1.5% |
| 2 | 77% | 100% | 12% |
| 4 | 94% | 100% | 43% |

So at strong shear it isn't a rare guard: it shapes much of the memory. These shares count any change above 1e-6 and say nothing on how large it is.

**What failed on the way**
1. *First reading: no word.* The exchange sum missed 1e-12 (5e-11 to 1e-9) at S = 4 with the cap. Cause, tested: my mirror shortcut lets rounding grow in waves that are their own mirror image. Those five runs were repeated on all waves (sum 1e-15). Line and equations unchanged, no sheared value seen before. The first five are kept.
2. *The cap map I took from `strong-shear-test/run/form.c` isn't the least one* where an average is nearly empty; a known answer missed. Replaced by the judge's construction, proven least on 20,000 random pairs. Any use of that option there needs a look.
3. `read.py` first counted the known answers wrongly (11 for 10). Corrected before any sheared run.

**Limits**
- One start (26 equal waves, nu .05, low speed), one direction of shear, no force, to 2 tau0. Nothing on settled flow, walls or high speed.
- With the cap at S = 4 the value at 32 ages is about -.0011 and at 64 ages -2e-6. That looks like step error; 128 ages weren't run, so "none found" there rests on one resolution.
- Partners beyond the net still fade the waves inside; a net that also drops that fading wasn't run.
- That the exact equations keep these averages possible is by construction, not run. Whether the capped answer is *right* isn't touched.
- Choices the plan left open are listed in plan.md; the start's strength is mine.

**What it tells.** A cap, or something that does its work, is needed in everyday use of this form, not only in odd corners. That 1c's cap is the right one isn't shown.
**Replay:** `run/go_controls.sh`, `start.py`, `go_runs.sh 0 1 2 4`, `read.py` (`RSBUILD` = a scratch directory; about 35 minutes on 4 cores).
