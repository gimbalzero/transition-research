# Do the small negative averages come from the rule for births? (Emmeline, 26 December; question and lines written before any run)
**Why.** Anatole's second program never goes negative; the bench does, slightly. Anatole changed one rule in the second program to the bench's and it went negative too (`push/second-program/report.md` on `claude/push-second-program`, bdb6b9c5). Ada asks for the same test here.
**The rule.** At age 0 the memory G is 1. The bench lets it enter the exchange as P, the projector on the motions above the border (1e-6 of the largest of their block and wave). A motion below the border then gets no share at its birth of what the exchange gives, but still pays.
**The option.** `whole=True` in `RealTime`: the birth enters as 1. Off by default. After its first step a birth is cut at the border by the cap either way.
**Runs.** N (Re_tau 20, energy 60) and D (Re_tau 60, energy 1), as Anatole's: 3 x 3 waves, 12 modes, not stirred, no past, window 1.5, border 1e-6, to t = 2; steps 0.02 and 0.01; births both ways. Each behind the row guard; if it isn't clear for all eight, nothing is printed.
Program: `tools/v2_bench_births.py`; a stopped run goes on bit-identically (shown on N, births whole).
**Lines, fixed now.**
| Outcome | What may be said |
|---|---|
| Births whole: no step below -1e-12 of the largest in any of the four runs | in these cases the bench's negative averages are made by its rule for births, not by form 1c |
| Below in some | the rule isn't the whole cause, or not the cause: the size with and without it is given |
| No step below -1e-12 with the frozen rule either | these cases can't tell |

Off must be bit-identical: `RTcheck` gives the same energy and hash as before.
**What it can't say, whatever comes:** nothing about RT1 to RT6, which run at Re_tau 150 with the frozen rule; they aren't changed and no word moves.

## Outcome (14:30 UTC; `run_logs/births.log`; row guard clear for all eight)
**The line holds: with births whole no step goes below zero in any of the four runs.** With the frozen rule 173 of 600 steps do.
| Case, step | Lowest average over the largest, frozen rule; steps below -1e-12 | Births whole | Largest change by the rule: energy; largest <uv> |
|---|---|---|---|
| N, 0.02 | -1.4e-4; 42 of 100 | none of 100 | 0.19%; 0.38% |
| N, 0.01 | -6.1e-5; 50 of 200 | none of 200 | 0.07%; 0.33% |
| D, 0.02 | -4.4e-7; 29 of 100 | none of 100 | 0.010%; 0.012% |
| D, 0.01 | -9.4e-8; 52 of 200 | none of 200 | 0.008%; 0.009% |

No map without certificate; the energy budget is the same both ways. The deepest dips come in the first few steps and shrink with the step.
**So, by the table above:** in these cases the bench's negative averages are made by its rule for births, not by form 1c. Two programs now show it.
**What it doesn't touch.** RT1 to RT6 keep the frozen rule and their words. Search N ("no cap", -1.1e-2 of the largest, `searches.md`) has no border and no projector, so this rule can't be the cause of its negative averages.
**For later runs:** births whole should be the rule. That is a change to a frozen program, so it is for a judge, not done here.
**Not tested:** Re_tau 150; border 1e-8; more waves or modes.
