# S1, "the rest knows a pair only as a sum": at second order from a Gaussian start (Tyra, 29 December 2026)
**Status: `HINT`, screen, at an audit.** Lines: [lines_s1_t2.md](lines_s1_t2.md). Program `s1_t2.py.txt`, numbers `s1_t2.log.txt`; 8 groups of 24 draws a spectrum, a trial of 4 times 8 draws before (s = 0.807, spectrum 1). No flow stepped.

| Spectrum | s: share of the quadratic push at t² that is no sum | f: part of <a v v'> S1 misses, over its non-Gaussian part | Controls |
|---|---|---|---|
| 1 | 0.818 +- 0.004 | 1.13 | all met (2.1%, 2.7 standard errors, 2.1%, 1e-31) |
| 2 | 0.829 +- 0.003 | 1.10 | **two missed:** d²R/dt² 4.1% (3% allowed); largest <a V> 3.6 standard errors (3 allowed) |

s grows from 0.6 to 0.7 at the smallest separation to above 0.8 from three steps on, where most of the weight lies; the last few separations of each spectrum hold almost nothing and scatter.

**By the lines as written:** spectrum 1 alone says "out" (line 0.5). The table asks for both spectra, and spectrum 2 has no answer, since controls were missed. **So the verdict of the lines is: no answer yet.**
**Where the misses come from** (looked at afterwards, `s1_t2_control.log.txt`):
- *d²R/dt²:* the formula is for the uncut equation, the draws for the one cut at wave 10. The two agree within 1.3 standard errors at waves 1 to 5, 8 and 9; the difference is at 10, where the cut takes modes away, and at 6 and 7. Spectrum 2 reaches further, so more is cut. The control compared unlike things.
- *<a V>:* with 72 entries and 8 groups, chance alone exceeds 3 in 85% of cases and 3.6 in 58%. The control was set without counting.
Both are faults of my controls, as far as I can see. That is for the audit to rule on, not for me.

**If it is upheld:** S1 is out in this form. At the first place where the claim speaks, four fifths of what the rest knows is joint: what the two places say *together*. Leaving it out misses the non-Gaussian part of <a v v'> by more than its own size, so S1 is there no better than the Gaussian rest alone.
**What would have broken:** "only a sum". Pressure at a third place comes from products of velocities that the flow itself made out of products; at t² two such steps join both places.
**Not shown:** later times, settled flow, viscosity, walls; that a form with a derived joint part can't work.
