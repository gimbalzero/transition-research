# Second order on paths against exact averages, a box in shear (Ortrud, 27 December 2026)
Plan for a judge; no test case was run. Read at db288363. HINT, one hand.

## 0. Settle these first
1. **On pair averages the claim can't be tested.** In a made-up sheared box (closures only, `seen.log`) the candidate + cap, 1c + cap and "linear + h" give the same averages within **.01 to .04** of what the partners do; without shear in the memory .10 to .22. Good energies would support all three alike. **They part in the answer to a nudge,** by .14 to .24 at some waves near one lifetime. So answers are the main reading (B), averages stand beside it (A).
2. **A standing rule forbids the run:** `push_12_26.md`, rule 5, no exact homogeneous-shear run without a written exception. Needed: Ada's exception **and** a judge's yes. B forms no pair average of the exact flow; A does, wave by wave, so it needs its own ruling. If refused, B goes alone.
3. **Rule 3 there:** simulations never choose among rivals. This may kill the candidate; if 1c comes nearer, that doesn't bring 1c back.

## 1. What is compared
**Flow.** Uniform shear A_12 = S, viscosity, no force, no rotation, no walls. Waves k = n/d, n whole, k(t) = exp(-A^T t) k; d is the net's density. Gaussian start R_k = c f P D P, f = k² exp(-k²) up to k² = 4, sum of tr R = 3, **nu = .08**. *Start I:* D = 1. *Start II:* D = diag(.5, 1.5, 1).
**Shears** S tau0 = 2 and 4; 0 as control. tau0: the candidate's energy-weighted answer at S = 0, d = 2, falls to 1/e (about 1.6). Ages 0 to **1.5 tau0**. By hand N is about 2, 7, 13 at .5, 1, 1.5 tau0.

**B (start I).** G(t,0) at k = **(1,1,1)** (filled), **(2,2,1)** (empty at the start), and **(1,-1,1)** at S tau0 = 0 and 4 only, where the cap acts. Exact: a tiny nudge in each draw's own flow, read along the nudged path, labelled at birth. Ages .25, .5 ... 1.5 tau0.
- E_X = largest stretch of G_X - G_exact / largest stretch of G_exact.
- With D = G_c - G_1c, summed over ages and entries: **a = <D, G_exact - G_1c>/<D,D>**, and its cosine. Candidate right: a = 1. 1c right: a = 0.

**A (starts I and II).** Y_k = R_k - (linear motion alone): what swirls handed each other. M_X = |Y_X - Y_exact|/|Y_exact| over all waves and entries, at 1 and 1.5 tau0; squares from two halves of the draws. Printed and saved: M, errors, seeds. **Never** k, b, -uv/k, any sum of R over waves, or R itself.

## 2. Rivals, predicted before any exact number (S tau0 = 4, d = 2; guesses)
| Rival | Formula | E | M |
|---|---|---|---|
| Candidate + cap | (3) to (8), C = G R | .20 ± .10 | .15 ± .08 |
| Candidate, no cap | same | same; .1 to .2 apart at (1,-1,1) | .17 ± .08 until it breaks |
| 1c + cap | S = Z = 0, h from present averages | .25 ± .10 | .15 ± .08 |
| Linear + h, cap | S = Z = 0, h from (5) | within .03 of 1c | .15 ± .08 |
| Kaneda's round form, cap | h from (5); L in G is k k^T A/k² - nu k²; full L in R | .45 ± .10 | .25 ± .10 |
| Linear motion | no partners | .60 ± .15 | 1, by construction |
| Trivial | B: linear motion times the wave's S = 0 fading. A: linear motion plus the S = 0 exchange | .25 ± .10 | .5 ± .2 |

*Told apart:* candidate from 1c in B only; cap from no cap at (1,-1,1); round memory and linear in both. **Never here:** 1c from linear + h.
*Win by chance:* any form that remembers longer than 1c may land nearer, hence a **and** cosine; linear feeding shared by all makes part of the peak, hence linear and trivial must fail; two waves and two shears of one start aren't four independent throws.

## 3. Order and lines
1. **Settled, closures alone,** committed before any exact draw in shear. d = 2: labels |n_i| <= 6 against 8; 48 against 64 ages; beyond the net dead against linear. Each change of G over its peak, and of Y over |Y|, **<= .03**, for every closure that gets a word. No third net, other wave or shorter range; a cell that misses is "undecided" and gets no draws.
2. **Power, closures alone.** Largest |G_c - G_1c| over the peak >= **.10**, else the cell says nothing on 1c. Same for cap against no cap.
3. **Controls (section 4), then S = 0, then shear, once.**

Errors: 95% from redrawn pairs (u, -u), the same draws for all forms; ends moved outwards by settling, net and step errors. A bar on E above .06 is "undecided"; no added draws.

| Word (B, each wave and shear, d = 2) | Line |
|---|---|
| **miss** | lower end of E_c >= .50 |
| **worse** | lower end of E_c - E_1c >= .05 |
| **better** | upper E_c <= .25; lower end of E_1c - E_c >= .05; a wholly in .5 to 1.5; cosine >= .7; upper E of linear and trivial above .25 |
| **undecided** | all else, or a missed check |

First that fits, from the top. Cap at (1,-1,1): **cap-better / cap-worse / undecided**, difference .05.
**Whole test:** *supported here* only with "better" at both waves and shears; one *miss* kills; else *no decision*, words listed, no leaning. If the gain over 1c at S = 0 is at least half as large, add "shear isn't shown to be the reason".
**A, each start, shear and age apart:** *follows* (upper M <= .25), *misses* (lower M >= .50), else *undecided*. "Round memory does worse" if the lower end of M_Kaneda - M_c >= .05. Always add: "doesn't tell the candidate from 1c".
.25 and .50 are the older test's lines; .03, .05 and .10 are mine.

## 4. Few waves, and where a closure must be right
1. **Density.** Same spectrum at d = 1 and 2: 32 and 256 filled waves, about **8 and 65** pairs sharing the fading. B at S tau0 = 4 is run at both. If E_c changes by <= .10, a miss counts against the form. If it falls by more from d = 1 to 2, a miss is the net's and kills nothing.
2. **Weak partners: here the candidate must be right.** Speeds times .1, S tau0 = 4, (2,2,1): second-order part within 5% of the exact one. 1c must miss by more, or the reading is blind.
3. **Random copies: a pair closure is exact, but another one.** M copies of |n_i| <= 1, S = 0; the product of copies b + c = a (mod M) gets exp(i theta_abc)/sqrt(M), one theta for all three legs. For many copies Kraichnan's closure **at fixed places** is exact (`ways.py`, "places"): its M <= .05 at 32 copies and under half that at 4. This checks draws, exchange and reading of A. **It can't vouch for the candidate:** copies have no common paths (judged, `push/system-behind`).
4. Halves of the draws agree; exchange sum 1e-12; known answers of both older programs.

## 5. What it earns
- **Supported:** "In one box, one round start put suddenly in shear, two shears, two waves: the candidate's answers lie within .25 of the exact ones and nearer than 1c's, to 1.5 lifetimes." Not: walls, settled flow, high speed, late ages, better averages, that the cap is right.
- **Miss,** controls met, density clear: kills **second order on paths with full answers as in (3) to (8)** at N of order one. Other ways to put them in stay open. If 1c and linear + h miss too, what they share is suspect (C = G R, strangers as partners). A miss at S = 0 too isn't about shear.
- **Cap-worse,** uncapped within .25: kills **1c's cap in this form**. **Miss at d = 1 only: the net.**
- *My odds:* no decision 60%, supported 15%, mixed 15%, killed 10%.

## 6. Programs and cost, three threads
| Piece | Have | Missing | Time |
|---|---|---|---|
| Closures | `round-start/run/joined.c` | round memory (tried in my copy, unchecked), density | timed 23 s at d = 2, label 8, 12 ages, S = 0; scaled: 8 and 14 min at 48 and 64 ages; **3 h** in all |
| Exact answers | `strong-shear-test/run/exact.c`, mode 1 | no rescaling, this start, net 32³ | logged 4.5 core s a draw at 24³ with given partners; counted, not timed: 100 draws at d = 2, 400 at d = 1: **5 to 6 h**; net 40³ and half step 1 to 2 h |
| Exact averages | `draws.py` | shear | timed 1.1 and 5.5 ms a draw and step: **under 1 h** |
| Copies | `ways.py` | draws with copies | guess 1 h |

Saves after each solve; under 20 MB, no fields. If only half can be paid: drop A and the copies, keep density.

## 7. Seen, and not checked
**Seen:** closures at S = 1.5 and 3, nu .1, 26 equal waves: another start, but a neighbour. The three waves and my lines were chosen knowing where closures part there; nothing exact was known. Strain 1 alike; strain 2 overflowed. S = 0: tau0 1.53, 1.57 (d = 1), 1.61 (d = 2). Exact draws at S = 0, nu .1, for time and noise only (4000 draws: .033 of |Y|), held against no closure. The strong-shear reports, so exact answers at (1,0,0) and (1,0,1) with given partners.
**Not checked:** settling at d = 2 in shear; 32³; noise of B in its own flow; `exact.c` mode 1 line by line; N by simulation. Whether nu, S or box come near the closed runs I can't tell without opening them: **Ada or the judge must compare.**
