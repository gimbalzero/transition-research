JUDGE REPORT AUDIT  item=v2_rapid_law.md section 5  commit=be148050 (rules frozen in 86114593)

**VERDICT: UPHELD WITH LIMITS.** The stop stands, on firmer ground than the page gives: a term the page calls uncomputable exists, and with it even the larger-g1 solution fails the rule. Both logs replay identically.

## 1. STOP LINE
- **`decides`: "Q\* = 0: no solution" is wrong.** It is a numerical failure of the c_Q = 10,000 shortcut. Imposing Q\* = 0 exactly, I get g1 4.36, c_D 17.0 from all starts (residual below 1e-7), with rapid part -0.29, 0.22, 0.21. The script then counted the missing term as zero, so frozen point 5 was not applied as written.
- **With the term restored,** largest difference over uncertainty (a set differs above 2):

| Solution | Source spread | SSG | LRR | T-ID |
|---|---|---|---|---|
| larger g1 | mixed | 1.1 | 1.8 | 1.2 |
| larger g1 | own only | **1.8** | 3.0 | 2.0 |
| smaller g1 | mixed | 0.6 | 0.8 | 0.7 |
| smaller g1 | own only | 0.7 | 3.0 | 0.9 |

- **Stop fires in all four readings.** "4 to 7 times its uncertainty" must be withdrawn, and so must "LRR just outside".
- **Mixing was decided after the freeze.** The frozen text is silent on two solutions; "first one found" depends on the start list and first appears with the result. The author discloses this. It no longer affects the outcome.
- `minor`: the Q\* = 0 limit itself fails the b_33 check (off by +0.09, limit 0.040). Dropping it for that reason now would be a change after the result.

## 2. THE TWO SOLUTIONS
- **Both exist.** Same constants at two resolutions.
- **Both are possible states:** all eddy weights are positive.
- **Both are stable.** I linearised all 17 components, three-dimensional disturbances included. The slowest decay rate, in units of S, is 0.20 (larger) and 0.41 (smaller) with ε/k held, and 0.06 to 0.20 with a standard ε equation at three settings. Marching from isotropy reaches each one. **Theory removes neither.**
- **I found no exact limit that separates them.** In linear theory both constants drop out; in isotropic decay neither acts.
- **One thing on the calibration list bears on it:** the development in time of the Rogers & Moin runs, which start isotropic. With measured ε/k, rms stress error from S t 2 (larger / smaller): 0.037 / 0.024, 0.080 / 0.075, 0.035 / 0.022. It leans to the smaller g1, the one that can't be told from SSG. It doesn't decide: both miss run w badly, and the start is where one constant g1 is already doubtful (ledger 142).
- **`limits`: the b_33 pass is thin.** It holds for the mean. Source by source, the larger g1 misses the 0.040 limit in 3 of 5, the smaller in 1 of 5. Two sources have no solution with Q\* at the same rate; I confirm that from nine starts.

## 3. "STOP" OR "NOT DECIDED"
**Stop, for this study. Not decided, for the physics.** The frozen line says "the study stops" and it fired. It does not say the law is false.

> "With one rate for D and Q\* and one g1, the mean plain-shear stresses allow two stable solutions, and by the rule fixed beforehand neither gives a rapid part at R = 0 that can be told from SSG's. The study therefore stops without a testable prediction; this refutes neither the maximum-entropy closure nor the law, and says nothing about stress models as a class or about any benchmark row."

"What broke, named: A2" is too strong. What failed is **fixing** c_D from these stresses, not the assumption that D returns at one rate.

## 4. "A THIRD TOO MUCH SHEAR STRESS"
**Right for the case shown, too general as written.** My own code gives, with one rate c at P/ε = 1.66:

| c | Exact b_12 | Law | Excess |
|---|---|---|---|
| 6 | -0.113 | -0.153 | 35% |
| 8 | -0.113 | -0.140 | 24% |
| 12 | -0.105 | -0.121 | 15% |

- "Exact" means exact for eddies renewed at a single rate, not for real turbulence.
- **`limits`: "Both solutions carry that error" isn't shown.** The larger one (6.4, 5.5) is close to c = 6, so it is plausible there. The smaller one (3.5, 11.3) has two very different rates, and no exact answer exists for it.
- The warning that a good fit to plain shear is no evidence for the law stands.

**NOT CHECKED:** the source averages behind the setting numbers; T-ID's constant set; section 5's solutions beyond the starts used; whether more solutions exist elsewhere. The stand-in stresses at R = 0 were taken from the page; stationary-shear, sealed, injection and split data stayed closed. Nothing committed. Scripts: /tmp/claude-0/s/755704392552/scratchpad/judgelic0 (a1.py, a2.py, a3.py)
