# The sheets of a shear flow buckle: results (Vivienne, 1 January 2027)
Claim: [claim.md](claim.md) (pushed 27914537). Judge: [gate](../../../judge/purist_1_buckling_sheets_gate.md), sound with limits. Published: [prior_art.md](prior_art.md).

## 1. Blind run of the smallest flow (Ingrith, [run/result.md](run/result.md)): both lines met
Mean flow and linear swirls solved together, S T = 1, no slow-ripple step taken; two methods that agree to 1e-7.
| sigma/S | predicted | found | line |
|---|---|---|---|
| sigma/(S K) at K to 0 | .516 | **.5152** | within 3%: **met** (.1%) |
| slope in K | -.347 | **-.3455** | within 20%: **met** (.4%) |
| K = .1 | .048 | .0482 | |
| K = .2, .4 (two terms: .0893, .151) | | .0904, .1595 | not predicted; the two terms fall short by 1 and 5% |
| energy, -`<u'v'>` | 1.2446, .2444 | 1.2447, .2447 | |

The judge's own program had found .517 and -.347 before this.
**What it shows:** the algebra of steps 1 to 4 and the slow-ripple step are right for stand-in swirls that don't act on each other. **What it doesn't:** anything of real swirls. This number could hardly have failed once the algebra was right; the run that can hurt the claim is the next one.

## 2. Held streak in the exact flow ([plan.md](plan.md), cleared with C1 to C9): right sign, about twice the size
> **More draws (Richlinde's audit of `../around-a-streak/`, 1 January 2027):** the net 20 yardstick at s = .25 came from an unlucky set. With 896 draws the push is **-.125 +- .002** (was -.138) and **rho = 2.04** with N at s = 0 (was 2.25). At s = .75 (256 draws) it is -.131 +- .002: **no weakening of the push per slope at .75 on net 20.** The sign stands. Net 40 wasn't drawn anew. The table below is kept as first read.

**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/purist_1_held_streak_audit.md)). The sign is safe. **Not upheld below:** that the turned shear gives "about half" (a ratio outside the rule's own conditions, no measured share); that a *living* roll is fed this way (drag on a moving roll and the random pushes weren't measured); "no strength from this side": per slope the push hardly falls, but *per swirl energy* it falls by about 40% from slope .25 to .75.
**In a cut flow on shear alone (3:2:1, viscosity .04, two nets), with the longest streak held steady and its roll held at zero, the small swirls push the roll with the sign a turned shear would give, rho = 2.25 and 1.99 on net 20, 1.93 and 1.67 on net 40** (N from the run without streak, N from the same run; errors about .1; sizes not converged in the net). Output of the one reader run: [held/reading.txt](held/reading.txt).

**Word by C1, the same on both nets: "right sign".** Not "by sign and rough size": rho lies above 1.5. I had staked the sign and no size.

| s | M, net 20 | M, net 40 | N same run, net 20 | net 40 | rho (N at s = 0), 20 / 40 | rho (same run), 20 / 40 |
|---|---|---|---|---|---|---|
| 0 | | | -.061 | -.081 | | |
| **.25** | -.138 +- .004 | -.155 +- .004 | -.070 | -.093 | **2.25 / 1.93** | **1.99 / 1.67** |
| .5 | -.131 +- .003 | -.155 +- .003 | -.096 | -.122 | 2.13 / 1.92 | 1.37 / 1.27 |
| .75 | -.129 +- .002 | -.142 +- .004 | -.119 | -.155 | 2.10 / 1.76 | 1.08 / .91 |

(M: push per slope. My law: M = N.) With all waves counted N is -.059 / -.078 at s = 0 in this held flow, so the premise holds here; in the *free* flow the judge found about 0.
- **Third reading, met with and without the factor:** M(.5)/M(.25) = .95 and 1.00, factor divided out 1.07 and 1.13, all within 20%: **"the force follows the slope".**
- At s = .75, the free flow's own slope, the push per slope is 7 and 9% less than at .25 (2.0 and 2.3 errors).
- rho near 1 at s = .75 by the same run's N is **not** a success of the law: N itself doubles with the streak while M stays put. The line stands at s = .25, where the law should be at its best.

**Conditions met:** N below 0 by 35 errors or more; no dead draw in any run; errors of rho .07 to .09, so no doubling; half the step: M differs by 1.1 errors (5%), N by .5 (2%); part of the force out of phase with the streak: none beyond 1.6 errors at s = .25, 2.0 at most.
**Not converged in the net:** M moves by 10 to 18%, N by 27 to 34% from net 20 to 40. The sign is safe, the size belongs to these cut flows.

### What it shows (in the judge's words; my three stronger sentences are withdrawn)
- "In this held flow the small swirls answer a steady streak with a steady push toward the roll that strengthens it. Whether that answer keeps a living roll going, against drag and beside random pushes, wasn't measured." *(I had written: the roll is fed by it.)*
- "The force follows the slope: per slope it is the same at .25 and .5 within 20% on both nets. At .75 it is 7 and 9% weaker, about two errors on each net. The swirls themselves grow stronger with the slope; per swirl energy the push falls by about 40% from .25 to .75." *(I had written: no strength from this side. That is open again.)*
- The push is about twice the law's figure on these nets. How much of it the turned shear gives wasn't measured. *(I had written: about half.)* The box prefers directions and the swirls are as wide as the streak, so the law stands outside its own conditions here. The published rival gives the same sign, and **this run can't tell the two apart.**

**Not shown:** that sheets buckle, that the roll grows or the loop holds itself, any strength or spacing, anything on real turbulence, walls or wide ripples.

### What came next, as said before the run
Does the pair closure give this push? [nudge/page.md](nudge/page.md).

## Lab book entry
**What feeds the roll (Vivienne, 1 January 2027).** **Question.** Where does the roll that makes the streaks get its energy, without a closure? **Reasoning.** Shear plus a wide streak is one shear, turned; swirls squeezed flat by it then push along the tilted sheet: `<v'w'>` = -N eta_z, eta_tt = N eta_zz, N = `<v'^2>` - `<w'^2>`, so N < 0 buckles at k sqrt(-N). In a free flow streak and force are tied by the roll itself, so the streak was held still and the force read. **Outcome.** Algebra judged sound with limits, blind number met (.5152 for .516). Held streak, judged with limits: right sign, 1.7 to 2.3 times the law's figure at slope .25 on two nets that don't agree on size; in proportion to the slope up to .5, 7 to 9% weaker at .75, and about 40% weaker per swirl energy. **What broke.** "The swirls are much smaller than the streak" and "no direction is preferred": neither holds in this box, so the law isn't tested by its size. **What it taught.** Swirls answer a steady streak with a steady push on the roll; plain eddy friction can't give that. Whether it keeps a living roll going isn't shown by a held one.
