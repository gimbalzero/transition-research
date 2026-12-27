JUDGE REPORT  mode=DERIVATION  item=push_rings  commit=b4bee4cc6e93fd2e97978e291ca96b7291666648  (Ephraim)

VERDICT: **UNSOUND** as a set of six claims. Claims 2, 3, 4 and 6 say more than the evidence carries. Claims 1 and 5 stand with limits.

| # | Claim | Verdict | In one line |
|---|---|---|---|
| 1 | Random runs for every net | **UPHELD WITH LIMITS** | sound, and no word of round 1 depends on it; "before a form was seen" is stated, not shown |
| 2 | Words of round 1 | **NOT UPHELD** as worded | all three deaths stand and every count reproduces; F3's "no decision" on B1 is a kill by the lines, so "one line only" is wrong |
| 3 | Size of the memory | **NOT UPHELD** as headed; the bracket **UPHELD WITH LIMITS** | "isn't fixed by these numbers" follows, "can't be fixed from inside" doesn't; it isn't a bound on the exact net |
| 4 | Direction of hand-down | **NOT UPHELD** | the reversal steps are right; both conclusions fail on a counterexample |
| 5 | F4's three proofs | **UPHELD WITH LIMITS** | right if every swirl is fed and has a loss; in time, for finite times |
| 6 | What F4 takes from outside | **NOT UPHELD** as worded | nothing fitted or measured, but more than one assumption, a chosen ratio of 1 and a chosen weight of 1/2; the list is incomplete |

Paths are under `reports/turbmom_ops/push/rings/`. My programs are in `/tmp/claude-0/s/565742362834/scratchpad/ephraim_calc/`, names in brackets.

## Claim 1. Change to random runs
- **Sound [supports].** For 2009 at half memory, my own random run (other program, other random numbers) agrees with the stored h: ln h off by -0.003 and +0.002, each ± 0.002. The linear answer at degree 18 is 2 to 5% off there, depending on the width. For 2017: -0.003 ± 0.004 and +0.002 ± 0.003 (`own2009.py`).
- **Favours no form [supports].** I scored round 1 again with the lines as written: linear answer where degrees 14 and 18 agree, else the random run (`lp.py`, `lpshow.py`). 64 answers settled the linear way; 3 of them are off by over 0.01 in ln h. At most one net moves in any count, apart from the number counted (34 for 35 at 1/2), and **no word changes**. F3's g: 18 of 34 and 22 of 40.
  My linear rule tries two widths near the exact energies, theirs three. Net 2047 at a third is not reached either way.
- **[limits] The order isn't proved.** The card existed, hashed and "held back", at 05:10 UTC (`status.md` in 07eb262), 3.5 hours before the exact answers were finished. The brief was corrected in that same commit from the inventor's report. The change of method first appears in 4b1d21a (08:42:38), 13 seconds before the card (08:42:51). Commits show the lines came first. That the examiner had seen no form rests on statements in the files.
- **[limits]** "6 of 68", "7% on 2009" and "a second program agrees" (`examiner/README.md`) have programs but no committed log.
- **[minor]** It is a departure from section 2 of the lines, declared as one, and not judged before use.
- **Widest wording:** "The random run replaced the linear program for every net. This departs from the lines, is declared in the commit before the card's, and changes no word of round 1. That no form had been seen is the examiner's and lead's statement."

## Claim 2. Words of round 1
**Recount** (author's script for the forms, the examiner's program for the bars; `recount.py`, `show.py`). All counts of A1, A2 and A3 match for all three forms at both strengths, 58 and 57 settled nets, 35 and 40 counted. Medians of W agree within 0.002.

- **F1 dead: yes.** A3: 44/58 and 47/57. E1, E2 and B1 kill it as well, from the logs.
- **F2 dead: yes.** A0, A1 (21/35, 25/40), A3 (58/58, 57/57), E1, G1.
- **F3's g, F1-line: fairly applied.** The card declares g as a choice, and the line for declared choices was fixed before.

| F3, g moved by 1.5 | worst twin | lesser twin | mean of twins |
|---|---|---|---|
| 1/2 | 18 of 35 | 17 of 35 | 18 of 35 |
| 1/3 | 22 of 40 | 20 of 40 | 20 of 40 |

  The line doesn't say which twin. At 1/3 every reading reaches "half", and a kill at either strength kills. Two of the three readings sit exactly on the line, so this is the narrowest possible kill.
- **[decides] B1 for F3 is a kill, not "no decision".**
  - Section 3 of the lines runs the form **in time**, fills what is missing "from the card's rule", and lists T² <= E_a <x_b² x_c²> as a violation. "One violation that stays" kills. "No decision" is defined as "none found, no reason".
  - The card does make a statement in time (the lemma's "In time, ..."), with T given by E.
  - The search found 989 such cases, and all 5 rechecked stay at tighter tolerance (`b1_F3.log.txt`). In my rerun of 60 fed cases without an emptied swirl, 14 break a bound, 7 of them still after 0.1 loss times, none at the end (`f3t.py`). So it isn't only the start.
  - The examiner says the word was given after seeing the numbers. The inventor counts it as a kill in time. In the **steady** state nothing was found, and that part stands.
- **[limits]** "Dead on one line only, because its clock needs a chosen number" then falls. Two lines kill F3: B1 in time and the F1-line. The clock's existence is unproved, and in 7 of 12 cases looked at no clock was found.
- **[minor]** F2's B1 "pass" has 330 unfinished runs and no check of its four-swirl averages. G1 for F1 is a pass if "carried numbers" means the 10 solved for. Neither changes a death.
- **Widest wording:** "F1, F2 and F3 are dead by the lines. F3 falls on its chosen ratio, at the edge of the line, and on impossible averages when run in time. No impossible average was found in its steady state. It beats the bar on 57 of 58 and 54 of 57 nets."

## Claim 3. The bracket
**Right, one number per rung.** With 0 < th_5 <= 1/N5, th_4 lies between 1/(N4 + c² a2/N5) and 1/N4. Deeper cuts nest inside. At fixed a1, a2 the limits go to zero and infinity as losses vanish. A ratio at any depth enters as g^(±1/2).

**Matrices.** For a ladder that only steps between neighbours, with positive losses, the bracket carries over in the sense of quadratic forms: 0 < Y5 <= 1/N5 gives (N4 + c² V'N5⁻¹V)⁻¹ <= Theta <= 1/N4. It bounds x'Theta x. **It doesn't bound single entries, and the rings are off-diagonal entries.** So it says nothing about the sign or size of the ring part.

- **[decides] It isn't exact for the net.** `answer.md` heads it "Exact".
  - The ladder keeps only the antisymmetric part and the diagonal losses. With unequal energies there are also gains (b), feeding that couples rungs two apart, and steps of three rungs (3 to 6, 4 to 7).
  - I put the exact energies and trio averages into both ends (`brac.py`, `brac2.py`). Exact hand-down outside the bracket, of 118 twin answers at 1/2 and 116 at 1/3:

| Version | 1/2 | 1/3 |
|---|---|---|
| gains left out | 36 | 0 |
| fourth-order gain kept | 21 | 5 |
| F1's completion | 1 | 0 |

  - On the 8 nets at 10 scales with one swirl fed, F1 at the exact energies hands down **more** than exact on 7 of 16 twins (up to 1.5 times). "F1 sits at the upper end" of the memory is no bound there.
- **[decides] "Can't be fixed from inside" doesn't follow.** What follows is that N, a1 and a2 don't fix th_5. The next couplings do restrict it, and for given losses the claim itself says the whole ladder fixes it.
- **[limits]** "Only the whole ladder closes them" isn't proved. For given losses it needs the continued fraction to converge. By my estimate it does if losses grow like the rung and a_n like its cube; without losses this argument fails. The order of limits (depth first or loss first) matters and isn't stated.
- **Widest wording:** "In the simplified ladder with one number per rung, energies, trio averages, a1, a2 and given losses leave the four-swirl memory between two finite limits. Each further rung narrows them; at a fixed depth they open to zero and infinity as losses vanish. These numbers don't fix the memory." Not: "it can't be fixed from inside", or that the exact net lies in the bracket.

## Claim 4. Direction
**Steps.**
- (1) f(Jm) = -J f(m), so J m(-t) solves too: **right.**
- (2) Partner with -T and reversed growth rates: **right.** "A state with T = 0" must read "with every odd average zero". "Attracts nothing" must read "attracts no whole neighbourhood", since a saddle attracts some starts.
- (3) A kept S forbids a steady state that attracts a whole neighbourhood: **right.**

**What doesn't follow.**
- **[decides] "Nothing is forgotten".** (B) is met by *every* closure that keeps energy when loss and feeding are off: S = total energy is smooth and not constant on any open set. So (B) excludes only forgetting the energy itself.
- **[decides] "Not singled out from its reversed partner".** Forward in time, one partner can attract and the other repel. The author's own correction in section 4 says so, and the next sentence there ("Under A nothing inside chooses the direction") contradicts it. The smallest example is dT/dt = u² - T², du/dt = 0: A and B hold, every start above -u ends at +u, and T's start is forgotten.
- **Counterexample inside the setting** (`cex2.py`): four swirls, four trios; energies and trio averages; no loss, no feeding.
  - Closure <x_b² x_c²> = E_b E_c + sum_s k_s T_s²/E_a, even in T, energy kept trio by trio, S = total energy.
  - It has a steady state with circling hand-down (T = -0.067, -0.5, 0.074, 0.43). Seven growth rates are negative, -0.34 to -0.37, and one is zero, along the energy. The partner -T has the opposite signs.
  - 10 of 10 near starts at the same energy end on it to 1e-14; 5 of 10 wider starts do.
  - *Limits:* I searched for the numbers k (up to 14), so it isn't a proposed closure. Its stated averages at that state meet T² <= E_a <x_b² x_c²>.

**Are the assumptions fair?** (A) is fair to closures by same-time averages that add no sign. (B) with S = *entropy* is fair to least-told closures, but the claim doesn't say entropy. Without loss, F3 and F4 break (A) through the positive root, so they are outside.
**Excluded:** under A, a state with all odd averages zero that attracts a neighbourhood; under B, any steady state that attracts a whole neighbourhood in all averages.
**Not excluded:** attraction on a surface of given energy, a chosen sign of T forward in time, partial forgetting, averages at two times, infinite sets, given losses.
- **Widest wording:** "For a finite set of same-time averages without loss or feeding, a closure that keeps the parity gives every steady state with trios a partner with reversed trios and reversed growth rates; the equations contain both. If the closed equations also keep a smooth function that isn't constant on any open set, no steady state attracts a whole neighbourhood." Nothing about where the direction of hand-down must come from.

## Claim 5. The three proofs (each step rederived)
- **Energy:** each trio's three A sum to zero. Right.
- **Steady positivity:** S is a sum of squares, and the matrix root keeps order, so X >= N4 > 0. The symmetric part of Gam0 is at least N3 > 0, and G >= 0, so x'Lx > 0. Dividing the balance by E_a and summing gives sum n(1 - F/E) = c² beta'L beta >= 0, hence E_a >= n_a F_a / sum n. Right.
- **Existence at every finite c:** solutions stay in a closed box of positive energies, the map is continuous there, and c = 0 has one regular solution. The degree argument holds.
- **In time:** d/dt[(1/2) sum ln E - (1/2) r²] = sum n(F/E - 1) + r.L⁻¹r >= -sum n, and total energy is bounded. No energy reaches zero, and r stays finite, at any **finite** time. Right. In 13 runs the bound was never broken.
- **[limits] Unstated conditions:** every F_a > 0 for the floor and for existence; losses positive. An unfed swirl gets E_a >= 0 only, and existence with positive energies isn't shown there. The bound in time sinks for ever, so it gives no lasting floor.
- **[limits] In time the stated averages do become impossible.** From starts made of real draws, 8 of 13 runs break T² <= E_a <x_b² x_c²> or a four-swirl bound: two of them for over 0.1 loss times, |r| up to 1.96 (`f4s.py`, `f4t.py`). The claim leaves out four-swirl averages, but "keeps energies positive" must not be read as "keeps averages possible". This is the violation that B1 names. In the **steady** state I found none: 1514 of the examiner's fed cases, 1 branch lost.
- **Program against text: yes.** W, b, V, X, Theta, Gam0, G and the rule in time match. `check5`, `check8` and `check9` reproduce their logs exactly. V agrees with Gaussian integrals (5e-15). F4's energies don't depend on how each wave's cosine and sine are named (1e-15, `phase.py`).
- **[minor]** The solver can lose the branch where the proof says a solution exists (four committed cases at loss 1e-5, one of mine).
- **Widest wording:** the claim as it stands, plus "if every swirl is fed and has a loss", "at any finite time", and "in time its trio and four-swirl averages can become impossible".

## Claim 6. What F4 takes from outside
**True:** nothing in F4 is fitted, measured or taken from a run.
- **[decides] The sentence holds numbers.** "Rungs alike" is th_5 / th_4 = **1**, and the strength is the two neighbours with weights **1/2, 1/2**. The program has these weights as parameters (`up`, `down`). F3's g = 1 also had a sentence behind it ("four swirls forget as fast as the trios around them") and was killed as a choice. F4 moves that ratio one rung up.
- **Same line, same nets.** Moving F4's ratio by 1.5 moves h by over d/2 (worst twin, as counted for F3) on 18 and 19 of 35 nets at 1/2 and 20 and 21 of 40 at 1/3, up and down. By the reading used for F3 that is a kill; by the lesser twin it is 17 of 35 and 18 of 40. The median move is 0.03 in ln h, as for F3. The weight matters less: at most 0.7% in the median (`check5.log.txt`).
- **[decides] More than one assumption.** Missing from the list in section 2:
  1. equal **memory** and mean **strength** are two statements;
  2. six and more swirls give nothing back to the trio beyond this ladder;
  3. gains are dropped from the step four to five;
  4. the positive root, which puts in the direction (named in section 4 only);
  5. pair averages between different swirls are zero;
  6. the rule in time, with four-swirl states following at once and the change of ln sqrt(P) dropped;
  7. losses n and feeding F as inputs, needed by all the proofs.

  N5 = N4 is on the list, but N5 is *known* from n, so an exact value is replaced by a chosen one.
- **[decides] "Exact: S is the true first curvature in time of the four-swirl states" is wrong** unless energies are equal. By Gaussian quadrature the missing part, steps of three rungs, is 2 to 9% at energy ratios of 2 to 3 and 43 to 50% at a ratio of 10, the feeding ratio of the marked nets. With the part common to all states taken out, 37 to 45% is still missing (`curv.py`, `eq.py`). W and V themselves are right.
- **[limits] The assumption is known not to hold on these nets:** a2/a1 has a median near 2 and runs from 1.3 to 8. The author says so.
- **[limits]** The words don't fix the formula. Two readers could take a1, a2 or their mean, and N5 or N4.
- **Against the project's rule** (`CLAUDE.md` rule 3; `goal.md`: an assumption "is stated in words, listed, and carries no number"; the count "chosen" must be zero): F4 meets "nothing fitted or measured". It doesn't meet "a number comes out of the equations, or it isn't used", nor "the one physical assumption".
- **May be said:** "F4 has no fitted or measured number. It replaces F3's chosen ratio by the assumption that memory is equal and strength averaged from one rung to the next, which holds a chosen ratio of 1 and a weight of 1/2, beside further assumptions and choices."
- **May not be said:** "no number from outside", "one assumption", "the clock is derived", or "taken from the couplings themselves" without the assumption beside it.

## Overall
**UNSOUND.** Statements that can't stand as written: claim 2 "on one line only" and "not decided"; claim 3's heading and "Exact" over the bracket; claim 4's two conclusions; claim 6 "no number from outside", "one assumption", the list, and the exactness of S.
**May be claimed:** the exact answers are sound; three forms are dead by lines fixed beforehand; F4's energies are provably positive and a steady state exists, under the stated conditions.
**May not be claimed:** that a lifetime or a direction *can't* come from inside; anything about a fluid. No flow, wall, shear or cascade was tested.

## Not checked
- F1's E1, E2, C, D and B2 lines, and all larger-net and slow-swirl rows: read from logs, not rerun. The full B1 search (60 fed F3 cases redone). `check6`, `check7`, `check10`, `check11` not rerun.
- G2's cost count. Uniqueness of F4's steady state. Published literature for claims 3, 4 and F4.
- That the examiner had not seen a form: no file can show it.
- My recount also yields F4's level errors on the used-up nets 2001 to 2060. I leave them out because a second test of F4 is running. They play no part in this verdict.
- I opened no closed file. For some minutes two of my programs ran at once, so I used two cores and not one. My calculation directory is left in place so that the numbers can be repeated.
