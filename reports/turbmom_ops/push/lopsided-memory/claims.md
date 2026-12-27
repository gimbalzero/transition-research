# Item for the judge: lopsided memory (branch `claude/push-lopsided-memory`, 2026-12-26)

Written by the lead from the reports beside it. The brief's question: when turbulence is slightly lopsided, how does the rate at which a swirl forgets depend on its direction, and can the equations of motion decide it with no number put in? All numbers are screen-grade. No main flow (S = 0) throughout.
**The memory meant in claims 1 to 4:** the average response of one swirl to a small kick, followed along fluid paths, wave labelled at birth (`tiberius/card.md`, (1)). "1c" means form 1c without its cap (`git show 789ee8e:reports/turbmom_ops/pieces/exact_motion/equation.md`).

    (2) G = P_k (1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C_k[R] + O(tau³),   C_k[R] = 2 sum_p (k.R_p.k) (P_k p)(P_k p)^T / |k+p|²
    (3) 0 = -nu (k²+p²+q²) T + sigma(R) + b.C4 + <fuu>          T = <uuu>, sigma its Gaussian source, C4 the four-swirl average beyond pairs
    (4) d/dt dT_kpq at t' = sigma'(R)[dR]

## Claims, in the words we want to use
1. "The first loss of this memory is exactly (2), in any single flow field, with viscosity and any force the kick doesn't change. It is a limit at age zero." (card, section 2; first test a1, a2)
2. "In that limit the loss is linear in the pair average, with one factor for round and lopsided parts. 1c starts exactly so, because it shares the pair loss equally between two swirls. A memory held round misses the whole lopsided term. The version with half the factor in the lopsided term and the full factor in the round one misses half of it. This isn't said of Kaneda's theory, and nothing is said about ages that aren't small."
3. "If the law of the stirring is left free, these pair averages don't fix the first-order average answer of this memory to lopsidedness: R at all waves, all two-time pairs of velocity and force at fixed places, and the round memory. By example: ensembles P and Q of frozen plane waves, same strength at s = 0; differences 0.25, 0.39, 0.52 (B shape) and 0.27, 0.40, 0.53 (A shape) at round memory 0.6, 0.45, 0.3, for a² = 6, nu = 0.1, |k| = 2; smaller in weaker flow. The flows are laminar, each member is very lopsided, their exchange is zero, and the stirring isn't Gaussian." (reply, section 2; second test, section 1)
4. "Under the same freedom the first average this memory needs beyond pairs is the lopsided average of three swirls, at age³. Exchange and given pair averages of the stirring don't fix that term. The next, at age⁴, is the average of four. In two examples the free three-swirl part changes the answer by 0.02 to 0.12; no bound is known." (reply, section 3; second test, section 2)
5. "Add to any flow, at one moment, a weak field with zero mean, independent of the flow and of its force. Then (4) is exact at first order in the added pair average and first order in age. So the loss of trios already there can't change at once. It fixes a closure's source, not its memory, and separates none of the four versions." (reply, section 4)
6. "1c breaks that: after a sudden round addition, in a steady state without viscosity, its trios start to grow at half the exact rate. The cause is that its fading uses the present pair average for the stirrers' whole past (choice 7), not how strongly it answers lopsidedness. In a steady state the demand is silent." (second test, section 3; one program and paper, not checked with the cap)
7. "In a steady state stirred by Gaussian white noise, with nu > 0, (3) ties T to pairs up to b.C4, which is unknown and needn't be small." (algebra)
8. "With Gaussian stirring of given pair averages, and one steady state per stirring, pair averages of the stirring fix everything in principle. No closed way to compute the memory from them is known to us." (P2 in `marks_card.md`; first test; reply, section 1)
9. "The brief's question stays open: nothing here decides between the four versions at the ages and sizes that carry the exchange, and nothing here shows that pair averages can't decide it in turbulence."

## Who did what
Lines before the card (`marks.md`), lines for the card (`marks_card.md`), card, first test (`emerentia/report.md`), reply, second test (`emerentia/report_2.md`). Prior art: `prior_art.md`. Archive: `archive.md`.

## Declared
- `marks_card.md` was written after its author had read the card's numbers; it replaced line D5 of `marks.md` openly. The card's first pair of cases passed that line only at a large lopsidedness factor; P and Q replaced it in the reply.
- a² = 6 is the only strength in the author's program for P and Q. At a² = 4 the difference at round memory 0.6 is 0.218, under the line of 0.25; at a² = 1 it is 0.10, 0.20, 0.33.
- Withdrawn after the first test: "outcome 2", "the missing average is the four-swirl average", "that start is idle", "choice 4 doesn't enter", proof II as a claim.
- Mark 2.2 was not run, and no version was chosen.

## Search of our own work
Words: frozen field, steady solution, plane wave, ABC, Beltrami; mixture; present R, choice 7, jump; three-swirl, <uuu>; short age, square of the lag; shared equally, choice 4; law of the stirring, same pair averages (`theory_book`, `pieces.md`, `ideas/v2_equation_5` to `8`, `ideas/round_4`, `push/{memory-derived,no-go,large-exact}`, judge pages on these, `first_principles/lineD_theory`). Hits that bear on it:
- `ideas/v2_equation_6.md:17` and `first_principles/lineD_theory/LOOPD3_FREEZE.md:8-20`: the short-age loss for *Gaussian* motion, unjudged. Claim 1 adds "any field".
- `theory_book/README.md` section 3 and `judge/round_4_proofs_derivation.md`: mixtures satisfy every steady identity.
- `judge/no_go_pair_averages_derivation.md`: steady R and U already fix the exchange N. Claims 3 and 4 are about the memory, not N.
- `ideas/v2_equation_7.md:31`: that 1c uses the present R for the past one was known; the half rate after a sudden addition was not found.
