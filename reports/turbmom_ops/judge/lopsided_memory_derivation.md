JUDGE REPORT  mode=DERIVATION  item="lopsided memory"  commit=3f19bb13  (Radegund, 2026-12-26)
VERDICT: **SOUND WITH LIMITS.** Claim 6 is false as worded and must be narrowed; claims 3 and 5 need changed words.
Reason: (2), (4), P and Q, the age³ freedom and the half rate all survive my own derivation or program. But the half rate holds only for one kind of round addition, P and Q are unstable flows, and their size depends on chosen settings.

## Verdict per claim
| # | Verdict | Core |
|---|---|---|
| 1 | SOUND | exact through age²; say "through second order" |
| 2 | SOUND | follows from 1 and 1c's (4), (5) |
| 3 | SOUND WITH LIMITS | true by example; "difference" undefined, flows unstable; its list is shorter than it could be |
| 4 | SOUND WITH LIMITS | free part at age³ confirmed; sizes are two examples |
| 5 | SOUND WITH LIMITS | (4) exact; one condition missing; "separates none" too wide |
| 6 | **UNSOUND as worded**, sound when narrowed | "half" needs an addition in the same proportion at every size; the cap can be settled on paper |
| 7 | SOUND | an identity, not a result |
| 8 | SOUND WITH LIMITS | conditions missing; about unrestricted functions only |
| 9 | SOUND | right word, but it should not hide claim 2 |

## Findings
1. **[decides claim 6] "A sudden round addition" is too wide.** Rederived: in a steady state without viscosity 1c's (2) and (4) give ∫(h_k+h_p+h_q) GGG dτ = 1. After R -> (1+c)R the source rises by 2cσ, and the loss of old trios rises at once by cσ, because h is linear in the present R. What is left is cσ.
   - This holds for the **whole trio average**: every tensor component, every trio shape, all three legs. It needs the same factor c at every size.
   - Other round additions give other answers. My program, trio of three equal swirls, growth over cσ, two grids equal:

   | Round addition at | exact | 1c |
   |---|---|---|
   | all sizes, same factor | 2 | 1.000 |
   | 0.9 to 1.1 of the trio's wave number | 2 | 1.920 |
   | under half of it | 0 | -0.194 |
   | over twice it | 0 | -0.332 |

   - So in the last two rows 1c's trios shrink at once, where the exact rate is zero. The fault is real; "half" is one case of it.
   - With viscosity the ratio is (1 + ν(k²+p²+q²)θ)/2, θ = ∫GGG dτ: between a half and one.
   - **Cap: ours is too narrow.** For c > 0 the cap is idle at that moment. Survivors G²R of every age above zero lie below the raised R, and at birth D - Ṙ <= 0. So the half rate holds for full 1c too, at that moment (paper only). Not shown for a reduction or a lopsided addition.
   - The cause given (choice 7) is right: with the stirrers' past R in h the jump is zero.
2. **[limits claim 3] P and Q are unstable, not "stability unknown".** One plane wave under its own force is the classical Kolmogorov flow. It is unstable to long waves above a/(ν|n|) = √2 (published, Meshalkin & Sinai; from memory). My calculation agrees: decay at 1.4, growth at 1.5. At a² = 6 the ratio is 24.5 and the growth rate 0.59, e-folding in 1.7 against reading ages 0.76 to 1.42. All strengths quoted (1, 4, 6, 36) are unstable in a large enough domain.
   - Stable strength needs a² < 0.02 here. There the differences are 0.003, 0.008, 0.017 at round memory 0.6, 0.45, 0.3. They aren't zero, so the *logical* point survives in stable flows. The *sizes* belong to unstable ones, which their stirring would not hold against noise.
3. **[limits claim 3] What the numbers are.** They are distances between time integrals of (U1, U2), divided by the larger. The claim must say "relative". My program: B 0.2532, 0.3866, 0.5184; A 0.2712, 0.399, 0.529; two grids.
   - A norm over the whole tensor gives 0.263, 0.402, 0.543 (B). Read at the age itself, not summed: 0.43, 0.65, 0.86. So the measure isn't flattering.
   - Settings matter. Flow wave number 1 is missing from the claim. At |k| = 1.5: 0.29, 0.44, 0.59. At |k| = 4: 0.07, 0.15, 0.27 (B).
4. **[limits claim 3] Is a telling average hidden? No pair average of velocity or force is.** Rederived:
   - R is equal at every s, not only at first order; f = ν|n|²u, so force pairs follow; the flows are steady, so two-time pairs do.
   - **Ours is too narrow here.** In one plane wave a particle's velocity never changes and the pressure is uniform. So all two-time velocity and force pairs **along fluid paths** are equal as well, and pressure pairs vanish. That is the kind of pair a path-following theory uses, and the card had excluded it. Add it (for P and Q only, not for claim 4's example).
   - What tells P and Q apart: averages of four or more (s against 2s), and the law of the stirring. Round memory is equal at first order; in Q it shifts at s².
   - **Worth:** a clean counterexample to "pairs fix this memory whatever the stirring's law". Little more. The memory isn't quadratic in the velocity, so such cases were to be expected. No trio, no exchange, no mixing.
5. **[supports 1, 2] (2) is exact.** Rederived term by term: terms linear in u, u' or the force average to zero (only gradients enter); the pressure answer to du lies along k; the pressure push carried by u gives C_k with its factor 2. My algebra, single fields of 3 and 6 waves, arbitrary du/dt (so any such force), viscosity on, uniform velocity added: miss 5e-15; half size misses by 0.50.
   Small print: k + p = 0 contributes nothing; for a force white in time average over the force, since one draw has a remainder of order age^2.5; "first loss" with viscosity includes -νk²τ. In 1c the equal sharing gives the factor, so "because" is fair.
6. **[supports 4]** Own program, own trio and 8 fields: 24 conditions, rank 24 of 40 weights. The age³ term on the 16 free laws is 0.79 at |k| = 2 (two grids) and 0.06 at 0.6; the part odd in u is zero below age³. "First beyond pairs" is right, since the other age³ terms are pairs. At age⁴, averages with the force and two swirls enter beside four swirls for general stirring. "0.02 to 0.12" takes the odd weight as large as the even one; the upper end is a best-chosen law and one of two ways to normalise.
7. **[limits claim 5] (4) is exact.** Rederived: trio waves sum to zero, so two w's at opposite waves leave two u's at opposite waves, and a pair inside one bracket would need k = 0. Hence <wwuu> = dR times R, with no bell curve needed. Changes:
   - **"Homogeneous in law" is missing**, though the second test asked for it.
   - "Fixes a closure's source" means the source's first answer to dR.
   - "Separates none of the four versions" is true only if each may use the stirrers' past average. Written with the present R, held memory passes for a purely lopsided addition, while half and full fail (second test, section 3). A rate set by a swirl's own present energy also jumps.
8. **[minor claim 7]** Right: with Gaussian white stirring <fuu> reduces to input times <u> = 0. It defines C4 and computes nothing. At high Reynolds number the viscous term is small and it says only that σ and b.C4 nearly cancel. Add "homogeneous".
9. **[limits claim 8]** Needs also: zero mean, pair averages at all time differences, stirring independent of the flow, viscosity and domain given. It concerns the *stirring's* pairs; that the *flow's* R then fixes the memory isn't shown. As in `no_go_pair_averages_derivation.md` (claim 7 there), it says nothing for or against a written-out form. Likewise claims 3 and 4 don't exclude pair equations for turbulence with one kind of stirring.
10. **[limits claim 9] "Open" is right.** The evidence shows slightly more: an exact demand at age zero, which held memory and the mixed-factor half version break. That isn't the brief's outcome 3, because no step leads from this one-swirl response to the trio at the ages that carry most of the exchange. Nor is it idle: the ages where (2) is good to 25% carry 1 to 15% of the memory's part with 1c's own curve, 2 to 23% with a bell (their log, not rerun).
11. **[limits] Lines and choices.** `marks_card.md` came after the card's numbers (592483cc, then be41f3f0) and replaced D5; declared. The author chose a² = 6 and |k| = 2 knowing the line 0.25; it is met by 0.003 at the first reading and missed at a² = 4 or |k| = 4. This doesn't matter for "not fixed", which needs only a difference that isn't zero. It does matter for "passes 0.25", which should not be quoted as a finding. a² = 1 at the third reading is 0.3245, so 0.32, not 0.33 (minor).
12. **[minor] Known before.** The tensor of (2) for Gaussian motion is in `LOOPD3_FREEZE.md` and the short-time factor in `v2_equation_6.md`; new to us is "any single field", a short step. Short-age series are published (Kaneda, Ishihara & Gotoh 1999, abstract only read). Mixing arguments go back to Landau and Kraichnan. (3) and claim 8 are textbook-type statements. That 1c uses the present R was known (`v2_equation_7.md:31`). claims.md declares our own hits but, unlike the card, not the published ones; no claim calls itself new.

## Wording allowed
1. "Through second order in age, this memory is exactly (2), in any single flow field, with viscosity and any force the kick doesn't change. It is a limit at age zero."
2. As written.
3. "If the law of the stirring is left free, these pair averages don't fix the first-order average answer of this memory to lopsidedness: R at all waves, all two-time pairs of velocity and force, at fixed places and along fluid paths, and the round memory. By example: P and Q, frozen plane waves of wave number 1, same strength at s = 0. Relative difference of the time-summed answers 0.25, 0.39, 0.52 (B) and 0.27, 0.40, 0.53 (A) at round memory 0.6, 0.45, 0.3, for a² = 6, ν = 0.1, |k| = 2; smaller in weaker flow and for smaller swirls. The flows are laminar and at these strengths unstable; each member is very lopsided, there is no exchange, and the stirring isn't Gaussian."
4. As written, with "(two-time pairs at fixed places)", "at age⁴ come averages of four, and of two swirls with the force", and "with the free part weighted as strongly as the rest".
5. "Add to any homogeneous flow, at one moment, a weak homogeneous random field with zero mean, independent of the flow and its force. Then (4) is exact at first order in the added pair average and first order in age. So the rate at which trios already there change can't jump. This tests a closure's source and whether its loss jumps. It doesn't test how strongly memory answers lopsidedness, if the loss is built from past averages."
6. "1c breaks that. Raise a round steady state without viscosity by the same small factor at every size: its trios start to grow at half the exact rate. For other round additions the error differs, and trios can shrink at once where the exact rate is zero. The cause is choice 7, not how strongly the fading answers lopsidedness. In a steady state the demand is silent. By paper the cap is idle at that moment."
7. As written, with "homogeneous".
8. "With zero-mean Gaussian stirring, independent of the flow, whose pair averages are given at all time differences, and one steady state per stirring, those averages fix everything in principle. This says nothing about any written-out pair equation."
9. "The brief's question stays open. At age zero the equations demand (2), which held memory and the mixed-factor version miss. Nothing here decides between the four versions at the ages and sizes that carry most of the exchange, and nothing here shows that pair averages can't decide it in turbulence."

## WHAT THE RESULT MAY CLAIM
- The start of this memory is exact, with one factor for round and lopsided. 1c has it, without cap and main flow.
- Pairs don't fix this memory if the stirring's law is free. Shown by example.
- Three swirls enter first, at age³, and the exchange doesn't fix their part.
- A sudden independent addition can't change the loss of old trios at once. In 1c it does.

## WHAT IT MAY NOT CLAIM
- "Outcome 2", "outcome 3", or that any version is ruled out for the exchange.
- That pair equations fail, or can work, for turbulence.
- That differences of a quarter to a half are typical, or that P and Q are flows their stirring would hold.
- That 1c's trios grow at half rate after *any* round addition, or that this explains any known miss of 1c.
- That 1c is right because its start is right.
- That the free three-swirl part is small, or at most 0.12.
- Anything about Kaneda's theory. That any of this is new in print.

## NOT CHECKED
The authors' programs (read in part, not rerun; my numbers come from my own); the size runs of claim 4 and the shares in finding 10; the single-flow construction u± = v ± sQ[v,v]; 1c's jump for lopsided additions; the cap beyond the moment of addition; stability of claim 4's flows; existence and uniqueness of steady states; any paper. `verify_logs.py` can't take the .txt programs. These numbers are screen-grade.
No closed file opened, no turbulence or wall flow run, no row, mark 2.2 not touched. Repository unedited.
Own runs (each under a minute, at most 3 at once, scratch removed): series algebra for (2); matrix program for P and Q, 5 settings, two grids at a² = 6; stability of one wave; age³ on one trio; 1c's whole-trio jump. Findings 4 and 7 and the cap are paper steps.
