# The sheets of a shear flow buckle: results (Vivienne, 1 January 2027; the held-streak run is still going)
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

## 2. Held streak in the exact flow ([plan.md](plan.md), cleared with C1 to C9)
Running, sealed.
