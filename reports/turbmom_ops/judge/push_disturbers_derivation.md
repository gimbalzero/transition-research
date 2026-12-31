JUDGE REPORT  mode=DERIVATION  item=`push/disturbers/page.md`  commit=58c7a5e4  (Adelswind)

# VERDICT: (1) SOUND WITH LIMITS. (2) SOUND only where no energy is exchanged. L, G1, G, H are HINTS, not ready to freeze. UNSOUND as worded: "any three of four", G1's "proof" without "one trio", G1's accuracy row
[H] by hand, [K] own program, [R] replayed.

## Rulings
**(a) Equation (1): SOUND WITH LIMITS.** Rates and noise sign re-derived [H]. Needs a Gaussian start and R > 0.
- "For ever at -tr L": right for a finite net. [limits] In a fluid -tr L grows without end as motions are added; not said.
- It is the pair balance times R^-1, summed: one sum fixed, no new constraint, not the ratio.

**(b) Ladder (2): SOUND WITH LIMITS, narrower than printed.**
- **[decides] Exact only where nothing is exchanged.** Swirl on swirl takes a product of m swirls to m+1, m-1 and, with weight sum beta_i, m-3 [H, K]. A two-neighbour chain needs sum beta_i = 0 in every trio; then b = 0 and T = 0. The page says only that f_m loses its sign.
- **[limits] "Rung m holds m swirls" and "f_m a number" don't go together** in general: from one trio, fours give fives *and other threes* [K]. By number of swirls, rungs are matrices; as numbers, they mix.
- "No finite number of rungs fixes r without loss": right [H]. Bounds: right for equal energies, balanced stirring and losses that don't mix products [H, R]; not for shear.
- *Known r:* 1.556 [R] is for very many weakly coupled partners. "Without limit" and the loss ratio (weak exchange) are right. **2 is a property of G1, not of the flow.**

**(c) Form L: HINT.**
- r -> 1 for smooth power growth: right [H, R]. "Any other ratio never converges": **without loss only.** With loss .03, end ratios 1, 4/3 and 10 agree to four digits at 64 rungs [K].
- **[decides] "Evenly" must also exclude an odd-even swing.** For f_m = m ± .5 the area at 4, 64, 1024, 16384 rungs is 1.0, 3.3, 12.8, 51; with the other sign it goes to zero [K].
- *Rule 11:* M is a numerical limit with loss, or once smooth growth is shown. Otherwise r = 1 is a physical claim, and the page's three nets speak against it (owned).
- **[decides] For many trios (3) isn't defined:** Theta_{M+1} and Theta_M act on different sets of products. For unequal energies or feeding L has no equation; its table entries there are intentions.
- **[limits] `six.py` climbs from one swirl,** not from a trio; not said.
- Energy per trio and uniform ride hold at any rung [H].

**(d) B marched: the zero is REAL for the page's march; that march is partly a CHOICE.** Own program, nothing singular at zero energy [K]:

| step | .05 | .025 | .0125 | .00625 |
|---|---|---|---|---|
| page's march: zero at t = | 2.5973 | 2.5954 | 2.5947 | 2.5944 |
| f from the trio's birth | 2.050 | 2.052 | 2.052 | 2.052 |
| disturbance's memory as a correlation: smallest energy to t = 5 | .0674 | .0674 | .0674 | .0674 |

- The time converges; marched on, the energy is negative. Draws hold that swirl at 1.25 there; the smallest energy of any swirl is .069 to t = 5. (1) forbids a zero.
- *Forced:* K = R3 at the trio's birth, f at the disturbance's birth [H]. *Not forced:* what "as long as the trio" means in a changing flow. Measured against its size at birth (page), the swirl empties; as a correlation, it doesn't. Both are (6) in a steady state. **[decides] The page doesn't own this choice.** (6) was judged as written for steady flow only.
- The correlation reading is no rescue: it reaches zero at other starts (two steps).
- Page's march, new starts to t = 6: zeros in 0 of 120 without loss, 0 of 120 at loss .3, 1 of 120 at loss 1.
- **Earned against B:** marched in its most direct reading it doesn't guarantee possible R, so no general proof exists for that march. Nothing is earned about settled, fed or many-trio B.

**(e) Other forms.**
- **G1.** Proof and M0 >= 0 are right for one trio [H]. **[decides] For many trios the root needn't exist:** M0 isn't positive in 58 of 400 nets (page's count), and f isn't symmetric in any [K]. Table: "proof" holds for one unstirred trio, rho >= 0. Slaved half: right [H, R].
- **G:** slaved swirl exact [H, R]; 2 om is chosen for that. No proof.
- **H:** R possible if q_k >= 0, slaved swirl exact for lasting pushers [H]. q_k and part of B_k are unspecified: a frame, not a form. Energy is lost, as stated.
- *Exclusion:* right for one shared T with a forgetting rate and Gaussian loss terms [H], not for every shared leg system. No derivation printed.

**(f) "Any three of four": UNSOUND.** Two triples are shown: H (no energy; never programmed) and B (no possible R). G1 and G have two each. Dropping the slaved swirl needs F, not cited; dropping the first slope needs G1 with r = 2 put in.

**(g) Accuracy.** Numbers replay.
- **[decides] G1 was run with rho = 0** (`marchG.py`), not the "rho as in r = 1" of its slaved line. Undisclosed.
- **[decides] A row is left out:** "the trio never forgets", .92 / .61. With loss G1 is no better.
- "The proof is paid for in accuracy" doesn't follow: G has no proof and misses as much.

**(h) Page and programs** agree on (2), (4) and the march, but for rho = 0 and `six.py`; numbers come from the logs. E breaks at once, as stated [H].

**(i) Tests.**
1. *Rung strengths:* can fail, **not ready.** Fix beforehand: the start; numbers or matrices; which motion is projected; losses and stirring; "uneven" (odd-even swing included) and "not settling" as numbers; the last rung; the true area when memory outlasts the run; error of high moments; other kept quantities. Five rungs can't show growth far up. At equal energies a pass says nothing about exchange.
2. *B:* done here; a repeat must fix the reading first.
3, 4. *G1, H:* fix rho, the matrix root, q_k and B_k first; compare with pairs that have their own two-time average.

## Free choices
*Owned:* last rung; r = 1; direction at unequal energies; root of M0; rho; 2 om; q_k, forgetting in B_k.
*Not owned:* how B's disturbance is measured in changing flow; om z lumped into M0 (only its cost is stated); rho = 0 in the runs; L's part in y; numbers or matrices; "evenly" without the swing; H's Gaussian loss terms.

## May be said
- "From a Gaussian start on a finite net without noise, int b^H T is exactly the order gained; settled, it grows at -tr L. This is the pair balance summed."
- "Where nothing is exchanged, a trio's memory is an exact ladder. Without loss no finite number of rungs fixes it; with loss and balanced stirring it is bounded from both sides."
- "If strengths grow smoothly, without odd-even swing, closing with equal neighbours converges. On three tiny nets growth wasn't even."
- "Form B, marched with each disturbance measured against its size at birth, empties a swirl the exact flow keeps, at one made-up decaying trio (t = 2.594, two programs). Another reading, the same in steady flow, doesn't there, but does at other starts."
- "For one unstirred trio G1 keeps R possible by proof; with r = 1 it gives a slaved swirl half its energy."

## May not be said
- That the ratio problem is solved, or L has no free choice.
- That B is refuted, or settled B gives impossible averages.
- "Any three of four"; that G1's proof covers many trios; that accuracy is the price of the proof.

## Not checked
Real waves, walls, shear; H; settled B; `told*` (not replayed); papers, novelty; G1's third derivative for many trios. Theory book read in part. `verify_logs.py` can't take .txt; I ran copies. Nothing refused, no closed file opened, repository unchanged. Programs: `b.py`, `sv.py`, `c.py` (part 3 needs a copy of `budget.py`).
