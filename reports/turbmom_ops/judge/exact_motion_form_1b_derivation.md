JUDGE REPORT  mode=DERIVATION + test audit  item=form 1b, pieces/exact_motion/page.md  commit=0f8aa2b8; additions 49788451  (Dorothea)

VERDICT
**Derivation: SOUND WITH LIMITS.** The map does what the page proves. But "moves the swirls least in energy" does not define the rule, and the size of its effect depends on the part left out of that sentence.
**Box test (2b, corrected): SOUND WITH LIMITS.** M1 and M3 hold as fixed, M2 and M4 fail. It shows non-negative averages at step 0.05 in this box, nothing more.
**Additions in 49788451: hold, with the limits below.** They change neither verdict.

FINDINGS
1. [decides] **Two choices, not one.** The page first fixes the survivors S_c = R^½ min(1,Y) R^½, and only then takes the least-moving map *to that S_c*. If "least moved in energy" picks the survivors too (all S' <= R allowed), the answer is another map. I built it only as a check of uniqueness. It also has M <= 1, M S M <= R (to 6e-10) and M = 1 where nothing is above one. In every random state tried it moves no more than the page's (median 8% less, up to 8.8 times less). The step-free limits differ too: page mS+Sm = y gg^H; joint least m = y ff^H/(2|f|²). In the page's box (step 0.1, 20 units):

| Case | Largest share, page | joint least | State differs |
|---|---|---|---|
| round 3/3 | 15% | 2.9% | 0.2% |
| round 3/10 | 30% (0.05: 30%) | 9% (0.05: 8%) | 21% (0.05: 23%) |
| round 1/3 | 20% | 18% (third window 9 against 14) | 5% |
| largest 0/0 | 9% | 9% | 0% |

 All stay non-negative to rounding. So "15 to 30%" is largely a property of the choice of S_c.
2. [limits] **The proofs hold for full-range S.** I checked M <= 1, M >= 0, uniqueness, both sides emptied, M = 1 without clipping. In real 3-D each swirl has two directions across its wave: same proof. A mirror wave gets exactly the conjugate map. For **singular S** M isn't unique; the page says "full-range" but gives no rule.
3. [limits] **The formula without inverse is the same map** (2e-10 against the direct one), for 2 x 2 only. It can't serve between walls.
4. [limits] **Conserved and ignored.** Energy exact, because every leg carries one M, provided mirror waves get conjugate maps (unstated at 0f8aa2b8). Uniform carrying is a phase: ignored. Linear motion alone gives S = R, M = 1. But **where the cap acts, linear motion is no longer exact**: it removes growth the main flow gives. "Exact linear motion, energy and non-negative averages went together here" is overstated.
5. [limits] **It acts from birth.** At birth S = R and y is minus the exchange. So the cap starts at once along every direction from which exchange takes energy. In a steady sheared flow that is every direction living on production, although it isn't "being emptied". Its words don't cover this.
6. [limits] **Closed and defined?** Given R's history and the eighth form's h_s: yes, on all three legs, every age > 0, loss kept. Unstated: h_s isn't capped and reads the present R; R >= 0 is needed for the rule to exist. Capping once at the end gives another operator than capping all along (state 1.2% different in round 1/3), so "at every moment" belongs to the definition.
7. [limits] **"All 21 cases" is unfair unqualified.** At step 0.1 three cases go negative (-0.28, -0.005, -8e-4). The status line leaves that out. The -1e-18 values are only the program's floor: with floors 1e-10, 1e-15, 1e-20 they follow it and shares stay within 0.5 points. The cap on M acted in 3/3 (M up to 1.1), harmlessly.
8. [limits] **Marks were fixed first** (8857f3a, repeated d01223a) and not changed. The scripts came in only with their results. "Seven known cases" undercounts: test 2 failed in eight, a ninth at the coarse step, and every case had been run with relatives. Nothing was blind. The arithmetic repair is legitimate: same map, declared.
9. [limits] **Energy repair replayed at step 0.1:** 3/0 1e-3 to 1e-15; one-component 0/10 6e-3 to 2e-16; 3/3 to 6e-16. The cause is right. At 0f8aa2b8 it has no script or log, and M2 stays failed.
10. [limits] **What the rule is:** a physical claim with a hidden choice, not a safeguard. The inequality for real correlations is exact; using it for Kaneda's G, and as a cap, is assumed.

ADDITIONS (49788451)
- **Limit equation: right where S is full.** I compared it with the finite map: the difference falls in proportion to the step. Their c1 only compared steps with finer steps. Existence, uniqueness and emptying stay open, as the page says. Slip: at contact m is y/2, not y/(2 S_vv); it is y that diverges.
- **Three cases at 0.05 and 0.025:** replayed, all numbers agree. Five units cover the trouble in the two I timed (first negative at 0.6 and 0.1). So the step was at fault.
- **One map per mirror pair:** energy error below 1e-15, confirmed. The full list wasn't rerun.
- The checks for test 3 reproduce; test 3 itself is not judged.

STILL MISSING BEFORE JOINING
- One stated reason for S_c, or the shares under both readings.
- Positivity for all times jointly: only pairs are secured, and the touch-zero argument is no proof.
- Moving wave vectors, viscosity, a steady state, larger boxes, walls (nearly empty directions; no 2 x 2 formula).
- **Round limit:** steady round turbulence has G <= 1, so M = 1 and Kaneda's constant is untouched. Decaying round turbulence is not covered: the cap acts there where exchange drains.

MAY BE CLAIMED
- "Form 1b holds every pair correlation at or below one with a map that never amplifies, conserves energy exactly, ignores uniform carrying and leaves steady round turbulence unchanged."
- "In a small box with fixed wave vectors, no viscosity and 20 time units (one case 60), averages stayed non-negative in all 21 cases at step 0.05; three went negative at step 0.1, and not at 0.025 over 5 units."
- "It rests on two choices: which survivors are allowed, and the least-moving map to them. The share, 15 to 30% with stretching and turning together, belongs to these choices."
MAY NOT BE CLAIMED
- That averages are guaranteed; that "least moved in energy" is its one assumption or defines it; that linear motion stays exact where it acts; that all marks held; that it is derived, a mere safeguard, or ready to join.

NOT CHECKED: the full 21-case replay (nine replayed at one or more steps); counterexample A; literature claims; 60-unit run; the first-order claim in weak shear; the alive test.
RAN: my.py, a.py, m.py, b.py, lim.py, j.py, jc.py, neg.py, step1.py, their capped.py. Queued batches ran well over five minutes; the longest single run took about that. Repository unchanged, except the fetch asked for.
