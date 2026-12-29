# Flow A: a test bed for memory on the fluid's paths (Hallveig, 29 December 2026; screen-grade, one hand, not yet audited)
**What it is.** A flat decaying flow (v, w) in the plane across the stream, u carried by it with source -S v, all uniform along x; nu = .02, 160², 200 draws from a Gaussian start, read at t = 2. Program `flow_A.py.txt`, log `flow_A.log.txt`, checks written first (`build_A.md`).
| Check | Result |
|---|---|
| 1 edge share below 1% | vorticity .06%, u .53% (worst draw) |
| 2 flux from fields and from paths | .2243 and .2240, difference -.0003 +- .0006 |
| 3 grids 128² and 160², same waves | same to .01% |
| 4 ride along the span | flux the same to .01%; path curve the same draw by draw to 1e-5; **curve at fixed places lower by 54% at age .5** |
| 5 200 draws | flux -<uv>/S = .2332 +- .0038 (1.7%) |

**All pass, at the second try.** At the first, on 128², checks 1 and 4 failed; causes were found (grid; sampling), the change was pushed before the second run, and check 4 was made exact. The draws are the same, so this was not blind.
**The curves a closure can be set beside** (40 draws, <v(t) v(earlier)>, .278 at age 0):
| Age | .5 | 1 | 1.5 | 2 |
|---|---|---|---|---|
| on the fluid's paths | .207 +- .007 | .076 +- .005 | .019 +- .004 | .011 +- .003 |
| at fixed places | .286 +- .009 | .251 +- .009 | .179 +- .009 | .092 +- .009 |
| at fixed places, with the ride | lower by 54% | 82% | 103% | 94% |

*To mind:* without a ride v at a place lasts **longer** here than v on a path. The energy was higher at earlier times, so these aren't correlation coefficients. My guess, not tested: large vortices sit still while fluid circles in them.
**May be said:** a resolved, cheap, exact flow in which a closure's account of the memory of a passively carried velocity component can be compared with draws.
**May not be said:** anything on pressure's part in momentum, shear acting on swirls, stretching, steady turbulence or walls. A pass here is no pass for shear flow; a miss is not a reason to drop a closure.
**Cost:** about 3 core seconds a draw, 5 with paths and controls. **Not done:** any closure; the parameters varied by two; steady stirring.
**How another version uses it:** solve the closure for a flat round decaying flow from the start spectrum in `build_A.md` (|w|² ~ k⁶ exp(-k²/8), mean v² = 1), give M(s) and the flux at t = 2, and set them beside the table. Lines before the comparison.
