# After R = -1: is there a second rate worth running? (paper study)

**Status:** 2026-12-23, for the coordinator and the judge. Nothing run, no sealed file read. Numbers: `validation/turbmom_v2_hst_second_rate.py` and `turbmom_v2_hst_pilot_causes.py`, each with its log. Finding it follows: [pilots](v2_hst_pilots.md).

## 1. Can another rate replace R = -1? In the balances, yes
- **R = -1 isn't special for either reading.** With constant coefficients b_33 and |b| are the same at *every* rate, so reading 1 has its two checks for any pair. The rapid part gives six numbers for four coefficients, two checks, at each of the rates below; L has five checks. At R = -1 one coefficient separates by itself, which is convenient, not needed.
- **Smallest change found in about 80% of campaigns** (S t 3000, all rules, no mode; interpolated from the table):

| Second rate | Rapid part 0.5 / 1 gap named | L: g1 by 30 / 45 / 60% named | Smallest found: rapid; L |
|---|---|---|---|
| -1 | 48 / 78% | 41 / 69 / 81% | about 1 gap; 60% |
| -0.75 | 57 / 92% | 61 / 86 / 95% | 0.8 gap; 40% |
| **-0.5** | 62 / 90% | 70 / 93 / 96% | **0.8 gap; 35%** |
| -0.25 | 57 / 70% | 67 / 90 / 95% | 1.4 gaps; 40% |

**But every rate between 0 and -1 has the runaway mode,** and that hasn't changed: exact, no pressure strain, growing at 0.46 S (R = -0.5) or 0.39 S (-0.25, -0.75) at our size, and faster at higher Reynolds number.
- *If it holds at most 20% of k,* the rapid and L readings survive by the recipe: a full gap is still named in 74 to 77%, false "varies" 0%. Reading 1 is lost above 5 points; just at the edge it reads a false "varies" in up to 19% (-0.75).
- *What the recipe doesn't cover:* the mode's own gradients strain the eddies. That goes into the slow part, so **L would be read in a flow the mode has changed.** My made-up mode does no such thing.
- *Whether 20% holds can't be found on paper.* Its closest relative, convection in a periodic box, has the same kind of exact runaway solution; there its growth is limited by numerical noise and resolution ([Calzavarini et al. 2006](https://arxiv.org/abs/nlin/0602040), read in part). My odds that R = -0.5 stays under 20%: 25%.

## 2. Reynolds number, from sources first

| R | Source, box | Sustained above | Margin at S Lz²/ν = 1000 / 2000 / 3000 |
|---|---|---|---|
| 0 | Sekimoto et al. 2016, sheared box, S Lz²/ν (text) | about 500 | 2 / 4 / 6 |
| 0 | Lesur & Longaretti 2005, cube, S d²/ν (figure 4, by eye) | about 1500 | - |
| -1 | the same (figure 7: printed fits, taken from R = -1.004 to -1) | about 4600 | - |
| **-1** | **my estimate:** 500 × 4600/1500 | **about 1500** | **0.7 / 1.3 / 2** |
| -0.25, -0.5, -0.75 | the mode's own threshold, 91, 79, 91 (exact) | not measured; unstable to small disturbances from there on | 11 to 13 / 22 to 25 / 33 to 38 |

- The estimate for R = -1 assumes that the ratio between the two rates is the same in both boxes. Nobody has shown that. **It agrees with our pilot dying at 1000.**
- Rincon et al. 2007 quote 1500 at R = -1 for the cube; that contradicts the figure. A walled flow at R = -1 lost its turbulence up to about 1300 (Bech & Andersson 1997, quoted there; Reynolds number defined otherwise).
- R = +0.1 is worse: figure 4 gives roughly 5000 in the cube.

## 3. Cost (4 cores; steps from the R = 0 pilot so far, seconds from the code page)

| S Lz²/ν | Whole campaign, second rate as dear as R = 0 / twice as dear | R = 0 part alone |
|---|---|---|
| 1000 | **4.4 / 5.6 machine-days** | 3.0 |
| 2000 | 35 / 45 | 24 |
| 3000 | 118 / 151 | 82 |

- **R = -1 therefore needs at least 35 machine-days,** at a margin of only 1.3.
- *Reuse:* the R = 0 pilot counts for nothing but length and cost (plan). R = 0 production runs serve any second rate, **only at the same Reynolds number.**

## 4. The missing check: nonlinear flow with rotation
- Brethouwer's runs cover **R = 0, -0.5 and -1,** not -0.25 or -0.75, up to S t 6 to 14 from a fast start. They test the split and the Coriolis terms in a real nonlinear flow. They don't test a long run or a grown mode.
- Series A used 576 × 448 × 288 points at R = 0 and -0.5. By scaling, about 20 s per step and 200 to 400 steps to S t 8: **1 to 2 hours per rate,** if 15 GB of memory suffice (not checked). His start field isn't published as data, so ours can only match its statistics.
- **It should be run before any further rotating production,** whatever is decided here.

## 5. Recommendation: no second rate now
1. **Stop the two-rate campaign.** R = -1 costs 35 machine-days or more at a thin margin. R = -0.5 is affordable, but most likely shows the box.
2. **Open the derivation of the rapid coefficients now.** By the coordinator's order it comes first if the rapid part varies or both do, and theory (ledger 140, 141) already says it can't stay constant. By my odds before the pilots, the campaign would have led elsewhere in about one case in ten (only L varies 8%, both constant 3%).
3. **Then use R = 0 production as its blind test:** the derived law predicts three numbers of the rapid part in a slow, balanced state, frozen before the runs. The stresses there are roughly known, the split isn't. A1, A2 and A1c cost about 3 machine-days. That gives R = 0 a purpose it doesn't have as "data only".

**The strongest argument against:** this drops the only planned measurement of how the rapid part changes with rotation. A law derived without it can be tested at one slow state only, and three numbers at R = 0 can't tell a right law from one that is right there by luck. A pilot at R = -0.5 costs 0.3 to 0.5 machine-days and would settle the mode's share, the very thing I can only guess. *If the judge weighs that higher,* the order would be: Brethouwer's check at R = -0.5, one pilot with the 20% limit fixed beforehand, one try.

## 6. Not checked
Whether the mode stays below 20%; how it changes L; the carry-over between box shapes; memory for Brethouwer's grid; other sources for the range between 0 and -1 in periodic boxes (two searches found none).
