# Version 2: what goes in, one at a time (owner, 2026-12-24)

> **Since 2026-12-25 the work runs in parallel pieces, see [pieces.md](../pieces.md).** This page stays as the record of step 1.

Each step stands on paper and is judged before the next one leans on it. No new number at any step. Channel run on hold.

| Step | What | Rows that hang on it | State |
|---|---|---|---|
| 1 | Rotation and the main flow inside the exchange | rotation: 17 | **open.** Without walls and in round states a repair holds ([page](v2_spin_in_memory.md)); the rule [between walls](v2_linear_motion_between_walls.md) was judged unsound |
| 2 | Memory with the right constant in that structure | all | Ko 1.82 ([partner](v2_pressure_partner.md)), a miss, and unsound with mean flow; Kaneda's 1.72 has no structure for walls and shear yet; Okamura's theory to be read |
| 3 | Rough walls: exact geometry or its averaged drag, no fitted roughness number | 13 | not started |
| 4 | Supersonic heating: density and viscosity change with height, heat carried by the same exchange | 7 | not started |
| 5 | Other shapes: pipe, annulus, curved, open channel, free shear, sink flow | the rest | by argument only |

## Demands for step 1, learned from the ruling (fixed before the next attempt)
1. Weak shear and weak turning: first-order change of the exchange equal to the classical closure's, for general states, not only round ones.
2. The noise is written out, not only its average.
3. Uniform carrying of everything in the memory, partners included, changes nothing.
4. Energy, averages never negative, closure in R alone.

**What broke (rule 6):** squeezing two times into one. Each attempt replaced the exact motion between two times by one operator at one time, and the state R stood in the wrong place between its two halves.
**The lead written here first (Kraichnan's random coupling) was partly tried before** and forgot too fast; see [one or two times](v2_one_or_two_times.md), which also shows that the one-time family doesn't follow weak
shear or turning triad by triad. Open: a long memory in a model that keeps both times and stays non-negative (Marta).

## Where step 1 stands (2026-12-24, late)
| Family | Main flow and rotation | Averages never negative |
|---|---|---|
| Exact motion in the three-swirl correlation ([eighth form](v2_equation_8.md)) | right by construction | **no**: clearly negative in a small box with its own fading |
| One moment in time ([timed](v2_timed_family_shear.md)) | **no**: +131% and -69% in weak stretching | guaranteed |
| Random coupling, both times (archive) | right by construction | guaranteed, but forgets 2.6 to 5.6 times too fast |

**Choice of the coordinator for the next try:** start from the first family, because it has the physics right, and ask for the missing guarantee in words: *no swirl can give away motion it doesn't have.* Where the exact exchange respects
that, nothing changes. Where it doesn't, the nearest exchange that does and still conserves energy takes its place. No number enters, but "nearest" is a choice that has to be argued, not picked by result. To be fixed before it is
tried: what nearest means, that it isn't active in round turbulence, and how often it acts. If it acts most of the time near walls, it is a crutch and is dropped.

**Outcome (2026-12-25): that rule was tried and [dropped](v2_nothing_to_give.md).** It limited what is *delivered*. The judge's finding 5 says what the sentence really demands: if a swirl has no motion along a direction, **every
three-swirl correlation with that component is exactly zero**. That is exact, not an assumption.

**Next, not yet tried:** put the condition where it belongs, on the correlation itself: *a correlation can't outlive the motion it is made of.* When a swirl gives motion away, what is given away stops being correlated too. The judge's
quick variant of this ("correlation cut too") removed 0 to 6% over the same 60 units; that number has now been seen and is no evidence for a form chosen because of it.
Before any test: the equation with every choice stated; the full case list of the eighth form, 3/10 included; run to a steady state, moving wave vectors and viscosity included; the drop line on the largest share in any window, not on
an average over the second half.
**If that fails too, step 1 is stuck on this route** and the owner gets the options: accept averages that are checked and not guaranteed, or give up exact motion in the exchange.
