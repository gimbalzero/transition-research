# The project on one page

Kept under 60 lines by the coordinator. Details: [RESTART.md](RESTART.md). Updated 2026-12-23.

**Goal.** One rule for how eddies carry momentum, from geometry, fluid and driving forces; one governing equation, no fitted or tuned number. 1-D first: 115 rows, then a final
check of two more. **Now: 32 of 115 (version 1r); 11 of 52 outside our calibration flows.** Best standard model: 29, and 14 of 52. No model passes 51 of the rows. This page
gives totals only: passes and errors by family are in `b1d/distance.md`, which nobody opens whose task needs them unexposed.

## What we stand on
| Claim | State | What hangs on it |
|---|---|---|
| The benchmark's targets and limits (edition 2) are sound | judged, with limits | every score |
| The 1-D solvers are right for the wall flows and for our free-shear rows | judged | every score |
| Version 1: the eddy's length and strength from the stress and the distance to the wall | scored | all later versions |
| Terms that vanish in plain shear can't be set from our calibration flows | judged | any rule for rotation or curvature |
| One strength with rotation-blind coefficients can't respond to rotation | judged | rotation, 12 rows, and the rotating pipe, 5 |

## What is open
| Question | Who | Next step |
|---|---|---|
| Annulus and Couette-Poiseuille (28 rows): what do unequal walls change, and what the wall layer at low Reynolds number? | Clara | no test version yet; sources and a form for the low-Reynolds-number wall layer |
| Which of eight new ideas survives a fair test? | Maya | growing, then examiners |
| Can equations be tried in seconds without fitting to the benchmark? | Theo, Oscar | repair after the audit |
| Is SSG/LRR's free-shear check repeatable? | Theo, Rosa | final run, about 18:00 UTC |
| Is our own simulation code right? | Theo, Simon | check 5, 02:00 to 03:00 UTC on 24 December |
| Rotation and curvature (27 rows) | nobody yet | needs new physics; from the idea round |

## Closed, and what would reopen it
| Closed | Reopens with |
|---|---|
| Refit of a stress-transport model on our list | a derivation that names the assumption, a new source, or as a declared test version |
| "Every wall limits the eddy" as a sum over walls | a form not covered by Results 32 and 43 |
| Production runs of our own simulation | a judged freeze |

## Never
Fit to a scored row. Open sealed or final-check data. Change what is frozen to get a run through. Declare your own idea dead, or true.
