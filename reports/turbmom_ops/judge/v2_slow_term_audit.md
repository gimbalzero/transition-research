JUDGE REPORT  mode=AUDIT  item=V2 slow-term readings  commit=83b86ac
VERDICTS: 1. Channel test: UPHELD WITH LIMITS. 2. Rotating shear: UPHELD WITH LIMITS; the measurement stands, but not as proof of an explicit rotation term. 3. R10: the author is right and I was wrong.

All three logs replay.

**1. Channel**
- **Order (minor).** Criteria were committed at f64bf41 and the figure data at 83b86ac, about five minutes later. Git supports the order; it cannot show when the paper was opened.
- **Medians.** My own code gives -11.4, -4.1 and 2.1 (theirs -11.4, -4.2, 2.1), with the same eight stations. UNDECIDED is right.
- **5% gap and single reading (minor).** The gap shrinks to 1% by y+ 46. Giving it all to the slow 12 term gives -11.8, -4.5, 2.2. Changing that term by -5% to +10% gives (a) -10.6 to -12.7, (b) -3.5 to -5.3, ratio 1.96 to 2.4. The verdict never changes.
- **The window matters far more (limits).** Lowering the S k/ε floor from 3 to 2.7 gives 18 stations with medians -3.0, +0.2, 1.05. That would meet "removes". The median summarises a trend, not a state.
- **Wording.** "R6 is not a general demand" is fair. "R7 near the wall only" is fair for this channel, but by definition (b) the angle there is only 4 to 8 degrees. The sign reversal in the core is description only.

**2. Brethouwer**
- **Normalisation:** per S k, so per unit shear time, not per k/ε. The paper is not held. I checked the scale by closing the b budget from the digitised stresses. At R = 0 and St 6 it implies -0.048, 0.061, 0.058 against -0.064, 0.077, 0.066 listed. At R = -1 the small slow term is confirmed.
- **Factors:** 1.69, 0.28, 0.35, 0.24 recomputed. S k/ε lies between 13 and 18 at R = 0, -1/2 and -1, so it cannot explain 0.28. Nor can the amount of anisotropy, which is similar.
- **limits. The plain-shear baseline does not reproduce.** At St 6, HOM25 gives 0.119 where Brethouwer gives 0.312, although the rapid terms are close. Only ratios within the paper are usable.
- **limits. What it shows.** Slow pressure contains no explicit rotation; rotation acts through the eddies' state and history. So the slow term is not a fixed multiple of b at given S k/ε. It does not prove that a *law* needs explicit Ω.
- **limits.** "R7 confirmed at five rotation rates" is too strong. At R = 1/2 the slow components are 0.005 to 0.011, near the reading error. Dissipation anisotropy, which halved the angle in HOM25, is not given.
- **What it excludes,** at S k/ε of about 13 to 18 and low Reynolds number. My screen-grade renewal runs with isotropic return, at St 6, relative to R = 0:

| Law | R = -1/2 | -1 | -3/2 | +1/2 |
|---|---|---|---|---|
| measured | 1.69 | 0.28 | 0.35 | 0.24 |
| equal rate; Rotta or LRR slow term, fixed constant | 1 | 1 | 1 | 1 |
| `3 n·R·n / R_ii` (N, D) | 1.3 to 1.4 | **1.8 to 2.0** | 1.1 | 0.8 |
| age only | 0.9 | 1.1 | 1.1 | 1.3 |

  - All three rotation-blind laws fail at R = -1; the direction law goes the wrong way.
  - SSG's slow term varies with P/ε and was not computed. Closures with rotation in the triads are not excluded.
  - Nothing is shown at S k/ε 3 to 6.

**3. R10**
- The first stations of duct 2 (x = -0.125) read 0.464 and 0.440: difference **0.024**. My 0.052 was taken at x = 0, because my filter dropped the negative positions. Duct 1's 0.054 stands.
- The effect along the duct is about 0.09 and 0.06, as the page now says. My earlier "about 0.09" for both is withdrawn.

MAY CLAIM: undecided in this channel; rotation changes the slow term per unit anisotropy by up to about 4 times against plain shear in one simulation; fixed-constant and the tested rotation-blind laws miss it.
MAY NOT CLAIM: a law with explicit rotation is required; validity at our shear or at high Reynolds number.
NOT CHECKED: both papers and the digitisation against their figures; Okamoto; the Part 2 source table. My renewal runs used one grid and step. No closed file was opened. Worktree removed.
