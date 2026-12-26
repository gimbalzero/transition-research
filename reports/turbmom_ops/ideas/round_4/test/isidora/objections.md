# Objections and gap filling (Isidora, examiner). Written before any size was computed. Commit aa28581.
I don't know the outcome. I read the card, its script (which prints no size) and the theory book.

## Is the test fair to both answers?
- **Leans to small D.** A ring needs all four trios. Random waves and spins make some couplings tiny, and one weak trio kills the ring. Six swirls have one ring; each trio in a fluid sits in very many.
- **Leans to large D.** One ring with one sign: nothing can cancel. A model known to work shows the limit of the test: in the random-coupling model rings cancel by construction and a squares-only equation is exact, yet a single net of it could give a large D here. So a large D can't refute squares-only forms in a fluid. The card's wording ("can't be derived ... on such nets") respects this. Line kept.
- **"Half" is a choice.** D starts as c^2 and may fade at strong pushing, so the strength matters. 2/3 and 1/3 are reported for that. If the word would differ there I say so; the marked word stays the one at 1/2.
- **h can't cross zero** with two feeding levels (the card's sign result), so the logarithm is safe. I check h > 0 for each solve.
- The net is real-valued. In a fluid sigma is a phase between the two extremes.
- The 36 and 20 of 40 leave a wide middle. "No decision" is a likely and honest answer.

## Gaps in section 4 and how I fill them (fixed now)
1. **Orientation.** Swapping two swirls in A_a = |f|(m_c - m_b) flips a whole trio, so "which twin is +" is a convention. D has an absolute value and both twins are solved: no effect. I use the order of edges on each face and call sigma the product of my flips, starting from +1 for the net as built.
2. **Waves.** Corners 0, p1, p2, p3 with p uniform in the cube [-1,1]^3, numpy default_rng(seed); the six edges are the waves; redraw until max/min length <= 2; then six spins +-1 from the same stream. m_a = spin * |k_a|.
3. **|f_abc|** = |m_a+m_b+m_c| * 4 area / (2 k_a k_b k_c), the usual helical coupling (Waleffe). A common factor goes into c.
4. **"Two longest waves"** = the two smallest |k|, touching or not.
5. **Busiest trio** = largest exchange at weak pushing: max_a|A_a| * |B_t(F)| / n_t. Chosen once per net, so it can't jump during the search. Rival reading (largest max_a|A_a T_t| at the final c, mean of twins) is counted and, where it names another trio, reported.
6. **theta averaged over the twins** = plain mean of theta+ and theta-, theta = T/(c B) with each twin's own E.
7. **Search for c.** Start weak, step up by a factor 1.25, take the FIRST crossing of the target, refine to 1e-4 in the ratio, at degree 18 (coarse steps may use a lower degree, final refinement at 18).
8. **Not reached.** If B_t changes sign, a solve fails, or the target isn't met before c is 100 times its scale (scale: c^2 B_max A_max / n^2 = 1), the net is "not reached".
9. **Unsettled.** Degrees 14 and 18 at the same c differ by more than 0.005 in D, or h <= 0, or any E <= 0. Not reached and unsettled nets count in NEITHER column; the denominators stay 40. If the unsettled nets could change the word (either way), the word is "no decision".
10. **Width of the bell curve.** Not said. I use each swirl's own E_a (mean of the twins, degree 10). It is a numerical choice: the settled answer can't depend on it. I may test it on nets outside seeds 1-40, printing only the 14-to-18 change, never D.
11. **Controls pass if:** two faces flipped, |ln h ratio| < 1e-6; equal feeding, |h| < 1e-8 (theta undefined there, so same c); small c: at c = 0.1 and 0.05 of the half-strength c, D over the c^4 algebra (separate recursion on plain moments) is within 5% and 1.5% of 1.
12. **Second way.** One net (seed 1) by a long random run, E and h within 3 standard errors; and all nets again with one common width (mean of the E_a) as a check on the solver where it settles.
13. **Variations.** F 1/10 -> 1/3; n -> |k|^2; each on the same 40 nets, new c, same counting. Another word in either: "no decision".
14. **Squares-only estimate, no mark.** Edwards-type: theta_t = 1/(mu_a+mu_b+mu_c), mu_a = n_a - c^2 sum_t A_a (A_b E_c + A_c E_b) theta_t, T = c theta B, energies from the exact balance. It holds no number and no sign. Reported: ln(h_est/h+) and ln(h_est/h-).
    It is one squares-only form, not form 1c.

## Addendum, still before any net of seeds 1-40 was solved (changes to points 7, 9, 10 and 12)
Pilots on nets 1001-1006 (width.log; no D printed) showed two things.
- With w = E the expansion blows up with degree at strong pushing, since the tails are wider than the bell curve. With a wide common w, 14 and 18 can nearly agree while theta is still off. So w matters for how fast it settles.
- **New width rule:** w_a = E_a^(1-s), E_a from degree 10, s from {0.1, 0.25, 0.4}. Picked per net by the smallest 10-to-14 change in the energies, never by D. If degree 18 fails to solve (residual above 1e-6) or D is unsettled, the other two are tried in order of that change; the first that settles is used.
- Coarse search at degree 10, refinement at 18, at most 6 solves per target, ratio to 1e-4 aimed, 2e-3 accepted.
- Agreement of 14 and 18 in D is the card's test and stays the mark. Beside it I report the change of the energies, and D with a second s, as a warning light.
- The random run stays on seed 1; I may add the net that settles worst.

## Note after the first pass over the 40 nets (written after D was seen; no line touched)
8 nets were unsettled, most because the linear solver was capped at 250 steps. The cap is raised to 2 x 500 steps and those nets are redone. Same rules.
The word can't depend on it: 10 settled nets are above 0.05 already, and only 1 settled net is above 0.20.
