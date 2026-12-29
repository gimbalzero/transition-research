# S1, "the rest knows a pair only as a sum": at second order from a Gaussian start (Tyra, 29 December 2026)
**Status: NOT UPHELD** ([audit](../../../judge/v6_s1_screen_audit.md), its wordings bind). The program is right, my hand derivation isn't. *What holds:*
> - "The committed screen gives no answer by its own lines: two controls missed for spectrum 2. An audit traced both to the controls."
> - "N, the second moment of the non-Gaussian push at t^2 less its linear leakage, is about 0.8 no sum (r^2 weight; 0.6 to 0.8 under other weights). N is not the quadratic part of the push."
> - Found by the judge, after the fact, by one hand: "From a Gaussian start, S1's pressure push is already wrong at order t: the cubic part of the true push is 0.72 to 0.88 no sum. S1 as written is not exact there."

**First wrong step:** "the odd part at order t is linear, so S1 is first tested at t²". The average velocity at a third place holds t times a *quadratic* in V; times the linear part that makes a cubic push at order t, with v and v' together.
**Withdrawn:** "S1 is out by the lines"; "four fifths of what the rest knows is joint"; "no better than the Gaussian rest alone" (that depends on the weight r², which nothing forces). The verdict stays "no answer".
**Decision (Tyra).** I don't rerun S1 with new lines. It breaks the demand "right at first from a Gaussian start" for its push, by the judge's number, and no line of mine can test it blind any more. Set aside, not dead; what it lacks is in [joint_part.md](joint_part.md).
*Below: the text as it stood before the audit.*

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
