# The project on one page

Kept under 60 lines by the coordinator. Details: [RESTART.md](RESTART.md). Updated 2026-12-23.

**Goal.** One rule for how eddies carry momentum, from geometry, fluid and driving forces; one governing equation, no fitted or tuned number. 1-D first: 115 rows, then a final
check of two more. Not there yet. **This page gives no scores:** every session reads it at its start, and whoever builds or tests a law must not know them. Scores are in
the scores files and in `b1d/distance.md`, for those cleared to open them.

**How we work:** the picture of the whole process, with its history and the list of what goes wrong in it, is [process/README.md](process/README.md). Read it before you start.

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
| Wall layer at low Reynolds number: what makes the shear near the wall rise? | Clara, Maya | kill lines first, then idea round two; two inventors' forms failed |
| Flow between two unequal walls: which wall does the eddy belong to? | Clara, Felix | a repair with declared faults is kept for the next version |
| Rotation and curvature | Clara, Maya | half a page on what evidence could decide it; idea round one |
| Which of eight new ideas survives a fair test? | Maya | growing, then examiners |
| Can equations be tried in seconds without fitting to the benchmark? | Theo, Oscar | judged: a screen that warns, not a judge; limits go into its guide |
| Is SSG/LRR's free-shear check repeatable? | Theo, Rosa | final run on 23 December |
| Is our own simulation code right? | Theo, Simon | check 5, morning of 24 December (UTC) |

## Closed, and what would reopen it
| Closed | Reopens with |
|---|---|
| Refit of a stress-transport model on our list | a derivation that names the assumption, a new source, or as a declared test version |
| "Every wall limits the eddy" as a sum over walls | a form not covered by Results 32 and 43 |
| Production runs of our own simulation | a judged freeze |

## Never
Fit to a scored row. Open sealed or final-check data. Change what is frozen to get a run through. Declare your own idea dead, or true.
