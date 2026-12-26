EXAMINER REPORT  mode=EXAMINE  commit=f52eb3d  (Euphemia, 2026-12-26)
Item: Valerian's card, sections 1-4 and 6, and "D1(b) is the cheapest". Lines: Melisande, set B, order B0 B1 B4 B2 B3 B5. No line was moved. Own code; theirs read, not rerun.
Section 5 is Ambrosia's. All numbers are screen-grade. "Test object" = a rule built only to test a wording. It is no proposal.

## Verdicts
| Statement | Verdict | Deciding number, two ways |
|---|---|---|
| Theorem A as premised (P1 to P5) | **ALIVE**, sound with limits | least/greatest eigenvalue at the empty leg, 20 nets: -10.2 to -3e-4; eigenvalues, formula and trio average agree to 2e-15 |
| Answer 2: such a rule "**must** be singular where a swirl is absent"; "a cap is the price" | **DEAD as worded** (form, not core) | test object: smooth there, possible, right for weak settled flow: gap to N2 falls to 9e-13 (all legs stirred) and 4e-6 (leg a unstirred) at strength 1e-14 |
| "Cap idle on **all** settled weak states, so 1c keeps P3" | **DEAD as worded**; true if every swirl is stirred | unstirred leg: the cap acts in 24 of 24 states, survivors up to 1.55 x present; N_aa changes by up to 1.9% (two steps agree) |
| "The cap falls under P4, exactly" | ALIVE for P4; not as an example that also has P2 | paper; our judge: 1c's non-negative averages "argued, not proven" |
| Theorem B, step 1 "forces ... the same Gam" | **DEAD** | three different Gam: energy sum 4e-15; and by algebra |
| Theorem B, step 2 "possible for all C forces abs(Gam) <= 1" | DEAD if Gam may depend on averages, as the class says; sound for a fixed Gam | Gam up to 4e15 with noise still positive (-2e-14, rounding) |
| Theorem B, step 3, frozen couplings | **ALIVE** | 0.69435 by march and by quadrature |
| Theorem B as a clash for its class | **NOT PROVED** (steps 1, 2 and "D1b is given up") | object in the class: effect of long swirls falls 91-fold from r = 30 to 300, Gam -> 1 when weak |
| "Holds all known processes of the many-copies kind" | **DEAD** | W0 and W1 of the same card aren't in it |
| Theorem C, fixed X | **ALIVE** | paper, redone |
| Theorem C applied to rules whose X depends on R | **GAP** | X = R/tr R isn't a number, [X,[X,R]] = 0 for every R |
| Fault in the seventh form | **ALIVE, confirmed with its own h_s** | fall 0.95 to 1.09 in 4 of 5 lopsided states (kill below 5); full trio and commutator formula agree to 6e-5 |
| "Cheapest: D1(b)" | **PRICE OPEN** | B5 (1), (2), (3) not met |

**Idea** ("possible, exact memory and present averages exclude each other"): ALIVE in the wording of section 7 below. Nothing here kills a core.

## 1. B0 and B1
**B0 met.** A names P1 and P4 as premises on the kind of N; B and C name a class. The card says itself that "no process can" isn't shown.
**B1, Theorem A:** no system has all five premises.
| System | First premise it lacks |
|---|---|
| 1 exact equations | P1 (reverse all swirls: same R, other N) |
| 2 random copies, two times | P1 |
| 3 white couplings; 4 substance in a white wind; 7 noise plus loss | P3 as a rule |
| 5 weakly stirred flow, taken as the rule N2 | **P2 only** |
| 6 no swirls on swirls | P5: the push is zero |
| 8 exact steady rule | **P4 only**: N/e² has no limit. It has P1, P2, P3 |
| 9 Kaneda's theory | P2; shown on a case (form 8's judge: -0.17 to -1.8) |

System 8 alone already shows that P4 carries the weight.

## 2. B4: empty? No, but it rests on one corner
- A nontrivial member exists without P3: white couplings have N not zero and meet D0, D1a, D2a.
- The state with an empty swirl is an allowed start (start iv), so D0 does ask about it.
- But **no settled flow sits there.** With leg a unstirred, the exact flow has R_a = e² X, X > 0 in all 20 nets (least eigenvalue over trace 2e-4 to 5e-3; Lyapunov equation and driven linear system agree to 3e-16).
  From a start without an average of three swirls the exact order-e² answer never goes negative (20 nets, t = 0.1 to 100). The rule N2 does, at once (-15 of the trace at t = 0.1, worst net).
- So P3 says nothing at the contradiction point. **P4 alone carries N2 from settled states to a start that isn't settled.** The card should say this in its proof.

## 3. B2: Theorem A step by step
- **Step 1** right. **Step 4** right: product of the two eigenvalues is |<T,e>|² - |T|²|e|², zero only for T parallel to e.
- **Steps 2, 3 (limits in turn):** right with P4. Distance to the border value falls in proportion to Q_a. Order needed: strength to zero first, stirring of leg a second. Uniformity on all bounded R isn't needed. Enough is (P4'): *at one border state N[eR]/e² has a limit, and it equals the limit of n2 as Q_a -> 0.*
- **Does the exact weak flow respect P4?** On its own settled states yes, unstirred legs included: N_aa = e² N2_aa + O(e³). It is undefined at the border at fixed strength, since that would need Q_a = -N_aa, which isn't possible.
  The card's sentence "at that size N does change by a finite fraction" is therefore wrong for settled flow. What changes is the unsettled N, which depends on the average of three.
- **P4 broken by a hair is enough to escape.** Test object (`a_witness.py`): white-coupling exchange plus the rest of N2 multiplied on each leg by R(R + k)^-1, k = (trace R)^2.5.
  - Door condition: 0 at 1000 border states. Energy 3e-16. One-sided and two-sided slopes at R_a = 0 agree (138.5), so it is smooth there.
  - 24 runs from starts (i) to (iv), couplings 0.1 and 1, shear reversed: least eigenvalue -1e-17; three solver settings agree.
  - It equals N2 in weak settled flow (table above). It has a process [paper, not stepped]: white couplings plus du_a = S_a[R] u_a dt.
  - It departs from N2 only where R_a is below about e^2.5. That region can be made as thin as one likes.
  - It has two free choices (D4), gives up D2b for D2a, and slow carrying wasn't tested. So it is no answer to D0 to D5. It refutes "must be singular where a swirl is absent". The only singular point is all motion going to zero.
- **P1, stirring as an argument:** no escape. The border state is paired with its own Q_a = 0, so the proof runs for N[R, U, Q] too, with P4' in (R, Q). The card could claim this.
- **P1, finitely many extra carried averages:** two cases [paper].
  (a) Extras that may take their settled values while R_a is empty (rates, memories, pair-type averages): the same proof runs.
  (b) The average of three itself: escapes. R_a = 0 forces that average to be zero (Cauchy-Schwarz), so the pair "empty and pushed" isn't an allowed start.
- **P1, the past:** escapes for the reason in (b). In random copies N_aa on a settled past with R_a = 0 is the same negative matrix, but no start leads there.
- **P2 weakened:** one start is enough (a empty, b and c along decaying modes). "Only settled starts" stops the proof.
- **P5** right. Also met by turning alone. For homogeneous shear, step 3 needs waves that shear doesn't move (kx = 0), or walls.
- **Each premise is needed:** drop P1: random copies. P2: N2. P3: white couplings. P4: the test object, or system 8. P5: viscosity only.
- **Between walls** (own velocity-pressure code, 40 and 56 points): seven of their nine table entries agree to all three digits given (-0.326, -0.220; -0.726, -0.370, -0.461; -0.028, -0.036), the eighth to its last digit (-0.0325). The starred one is settled: **-0.0253 and -0.0011 are both right**, for the two choices of partner in a pair of equal decay. Valerian's guess holds.

## 4. The cap
- Every leg stirred, weak: survivors <= present. Right [paper; 200 random cases, largest ratio 1.000].
- Leg a unstirred: d/ds of the survivors at age zero is -N2_aa, which has a positive direction. So the cap acts at once, at the order that counts. Change of N_aa: at most 0.09% on roll-streak (6 directions of the push, two steps; 0.8% on the 20 nets, one step only), 0.15% with two loss rates, 0.6% with shear added, **1.9% for turning**.
- Flows are stirred at few sizes, so this is the usual case. The effect is small here; "idle" and "keeps P3" are still wrong for it.
- I used the map as our judge describes it, each age alone. `equation.md` isn't in this checkout.

## 5. Theorem B
1. **Energy.** S_a = Gam_b b_a b_b g_b C_c + Gam_c b_a b_c g_c C_b with three different positive Gam keeps energy for all b. More terms are free if memories needn't multiply. "Forces" holds only if one Gam per trio is *assumed*.
2. **Size of Gam.** C = 1 tests Gam only at that C. If the law depends on averages, only Gam C_b C_c has to be positive. A strength exp(+k²V²...) is then allowed, against the card's sentence. "Gam(t,t) = 1" is one more premise, not among D0 to D5: white couplings lack it.
3. **Frozen couplings.** g = J1(2kVt)/(kVt) confirmed (4e-6), 0.694/(kV) confirmed. D3b2 and D3c broken: right.
4. **From Gam = 1 to the class: missing.** The card's D1b binds weak, settled flow only, so Gam -> 1 only there. Test object: long-trio couplings that change at rate (kV)³/(nu k²)² (r/30)².
   | kV/(nu k²) | 0.1 | 1 | 3 | 10 | 100 |
   |---|---|---|---|---|---|
   | like-size memory kept, frozen | 0.997 | 0.81 | 0.47 | 0.18 | 0.02 |
   | same, moving couplings | 0.997 | 0.83 | 0.77 | 0.91 | 0.99 |

   It is a real process, energy exact in each draw (300 copies against its pair equation: 0.004). D3c: effect 9.1e-2 at r = 30, 1.0e-3 at 300. Exact D3b2 still fails at middle V (0.23 lost at kV = 3, the worst of my values), and the rate is a choice (D4).
   So "then D1b is given up for these trios" doesn't follow from the card's own D1b. What is given up is D4, and D3b2 at finite V.
5. **Width.** One number Gam per trio excludes the seventh form, W0 and W1 (operators in the noise). Invariant white-noise models (test-field, stored prior art) lack Gam(t,t) = 1.

## 6. Theorem C and the seventh form
- The proof is right for X that don't depend on R. For closures X does depend on R, and then only X f parallel to f at R = ff^H follows. The step has to be made per form: *is [X,[X,R]] zero at that form's own X?*
- Done for the seventh form, with its own h_s from the box |k|² <= 6 (`c_carry.py`): effect on R_k over k²V²(memory)R_k:
  | state | r = 30 | 300 | 3000 | fall 30 to 300 |
  |---|---|---|---|---|
  | round | 2.0e-4 | 2.0e-6 | 2.0e-8 | 100 |
  | one axis, mirror symmetric | 6.7e-4 | 6.7e-6 | 6.7e-8 | 100 |
  | general lopsided, seeds 1201, 1202, 1203, 1205 | 3.6e-3 to 1.1e-2 | 3.8e-3 to 1.1e-2 | the same | **0.95 to 1.09** |
  | general lopsided, seed 1204 | 3.4e-3 | 6.7e-5 | 6.4e-5 | 51, then none |

  Half the step: same to 1e-3. **So the fault is real, but not in every lopsided state:** where the memory and R_k share their axes there is none. The floor is at most 1.1% of k²V²(memory).
- This corrects a judged line: item 4 of the seventh form's ruling ("uniform carrying, large swirls: hold") covers the fading only. The card says so for uniform carrying, rightly.
- "Forced by Theorem C" (section 7 of the card, operator on the carrier) is too strong: structure on the carried swirls is excluded only in the limit of long partners and only where it doesn't commute with R.
- The effect W1 leaves falls 100-fold in the same states with my code (own h_s). That is one line of set A only.

## 7. B3: widest wording I would allow
- **A:** "A rule for N from present averages (mean flow, walls and stirring may be given) can't (1) keep averages possible from every start, (2) equal the exact weak-flow answer in settled flow and (3) carry that answer over unchanged, as motion gets weak, to a start with an empty swirl, if some push isn't an eigenvector of that swirl's linear motion. Real flow doesn't do (3): there the average of three swirls starts at zero."
- **B:** "Many copies with couplings frozen in time, or one fixed strength equal to 1: a held uniform velocity V cuts like-size memory to at most 0.694/(kV)." Nothing wider.
- **C:** "White noise plus linear loss with operators that don't depend on R leaves every R alone only if the operators are numbers. The seventh form keeps a small effect of very long swirls wherever its memory and R_k don't commute."
- **Narrowest corrections:** answer 2 and the draft lab book's "a cap is the price": "must be non-uniform in the limit of weak motion where a swirl is nearly absent; a cap is one way". Section 2, table row P4: strike "a rule without a limit where a swirl is absent" as the price of P4 and add that 1c's P2 isn't proven. Cap: "idle where every swirl is stirred". Table section 6: 1c under D1b "met where every swirl is stirred".

## 8. B5: the price
1. **Witness:** W1 isn't through set A (Ambrosia, same time). Line: price open.
2. **Same tried for each premise:** no. P4 was priced by 1c only. The test object gives P4 up smoothly and keeps P1, P2, P3, P5. Long-trio couplings that move keep D1b at the price of D4 and of D3b2 at finite V.
3. **Loss measured:** not on the card. Mine, bed S, all legs stirred, exchange without shear in the memory (number 1/(3d)) against the exact weak answer, 20 nets:
   | S/d | 0.1 | 0.3 | 1 | 3 | 10 | 20 |
   |---|---|---|---|---|---|---|
   | median relative error of N | 0.03 | 0.09 | 0.30 | 0.75 | 1.04 | 1.00 |
   | wrong sign of the roll-streak part | 0 | 0 | 0.15 | 0.32 | 0.57 | 0.52 |

   From S/d of about 3 the exchange is wrong by its own size and its shear part has a random sign. On the same measure giving up P4 costs nothing in the weak limit. This is a viscous memory in weak flow, not W1 with its own h_s, so it orders nothing by itself.
4. D1(b) isn't among the judged demands that may not be called cheap. No objection there.
**Ruling:** "clash proved for smooth weak limits, price open". Losses of P3 (shear), P4 (choices, D2b) and P1 (cost, carrying) differ in kind: a list, no order.

## 9. Worth another look if
- *"Must be singular":* a further demand (D2b, D3b2 or D4) is shown to exclude every rule that breaks P4 smoothly. *Theorem B as a clash:* D1b is asked at all strengths, or D4 or exact D3b2 is put among the premises. *"Cheapest":* W1 passes set A and the losses are given on one common bed.

## 10. What one reply should answer
1. Accept P4' and say in the proof that only P4 reaches the empty-swirl start? 2. Withdraw "must be singular" and "cap is the price", or show which premise my test object breaks besides P4.
3. Correct "idle on all settled weak states". 4. Theorem B: narrow it to frozen couplings, or prove it for Gam that depends on averages, with the added premises named. 5. Say why "all known processes" excludes W0 and W1.
6. Theorem C: restate for X that depends on R. 7. Withdraw "cheapest", or measure P1, P3 and P4 on one bed.

## 11. Not checked, and how it ran
- Bed B and heights for Theorem A's steps; the test objects against slow carrying (A10 to A12), D5, long times, cost; the process of the first test object by draws; W1 beyond one line; the walls version of the seventh form's fault; any paper; the author's programs weren't rerun.
- Couplings of bed S were made to sum to zero index by index (three-way), not as M_abc cyclic. Same demand.
- Runs that failed: a first fixed-step march of the test object overflowed and was replaced by stiff solvers (three settings agree). A first cap run hit its time limit; rerun with coarser steps and fewer directions. `c_carry.py` and `a_witness.py` ran up to two minutes, over the guide.
- Turbulent wall solves: 0. Laminar eigenvalue problems between walls: 36; the row guard called both flows clear. Nothing in the repository changed; no closed file or branch opened.
Files here: `a_net`, `a_capL`, `a_witness`, `b_two_time`, `c_carry`, `d_walls`, `e_price` (.py and .log).
