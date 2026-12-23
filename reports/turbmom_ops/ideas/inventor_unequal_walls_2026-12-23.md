INVENTOR REPORT  blocker=unequal-walls (principle-c1, annulus and Couette-Poiseuille)  commit=80ab532

**Bottom line.** One candidate can go to a judge, for the wall with no friction. **Nothing I found repairs the annulus.**

**SUMMARY** (all numbers screen-grade, off rows, no data compared)

| # | Candidate | Outcome |
|---|---|---|
| 1 | Every wall limits the eddy | survives; put before the judge |
| 2 | Strength and size from stress averaged over the eddy's reach | dead on channel centre |
| 3 | Two wall populations adding stresses | dead on paper |
| 4 | Any finite viscosity across the zero | moves annulus too little (one size tested) |

**CANDIDATE 1: every wall limits the eddy**
- **Broken assumption:** eddies belong to one wall, chosen by the zero of stress, and a frictionless wall owns nothing (ledger 9; version 1 §1).
- **Derivation:** a wall blocks normal motion whether or not it carries friction. Near a frictionless wall, momentum gives τ = G d (d is wall distance). With local strength √τ and length κd, U' = √(G d)/(κd), so U = 2√(Gd)/κ: Stratford's square root. Version 1 gives the velocity power 0.86 there (v2_supply_law §1).
- **Field form:** l = min over walls w of D κ d_w (r/r_w)^q min(|τ|/τ_w, 1)^p, with min(|τ|/0, 1) = 1. D = 1 − exp(−d_w √|τ|/(νA)), as now.
- **Constants:** none new. It removes two chosen items (mid-gap split, "frictionless owns nothing"). "Minimum" is itself a choice. A harmonic sum changes the channel and resembles ledger 145.
- **Plain channel and pipe:** exactly unchanged. In the channel the far wall's length is never smaller; the pipe has one wall. Plane Couette, open channel and single-wall flows are also unchanged.
- **2-D/3-D:** nearest point of each wall surface, |τ| as traction magnitude. Risk: near reattachment (τ_w → 0) the wall now limits eddies, which changes the ownership of ledger 112/113.
- **Screen** (version 1 against this, same inputs; u_τ h/ν is 600 on the strong wall):

| Case | Change |
|---|---|
| Stress-free wall, stressed-wall u_τ h/ν from 170 to 2000 | friction velocity −2.9% to −1.3% |
| Weak/strong u_τ = 1/2 | under 0.8% |
| Weak/strong = 1/6, same sign | weak wall −5% |
| Weak/strong = 1/6, opposite sign | weak wall **+21%** |
| Annulus, radius ratio 0.02 | inner C_f +1.9%, outer −0.15% |
| Annulus, radius ratio 0.1 and 0.35 | at most 0.55% |

  My version 1 matches `sigma.parallel` to 2e-6 at one Couette-Poiseuille point, and doubling the grid changes that point by under 1e-6 relative. The annulus was not cross-checked.
- **Cheap decisive check, written before any data reading:**
  - Data: simulated plane Couette-Poiseuille off the rows (Re more than 2% away), weak/strong u_τ at most 0.2. No solve.
  - Compute the needed length l = √|τ|/|U'| at points with d √|τ|/ν > 75 where the two rules' lengths differ by more than 25%.
  - **Line:** kill unless the new rule's mean |ln(l_rule/l_data)| is smaller than version 1's and the rule is within 25%.
  - My guess: 60% it passes.
  - A possible source is Johnstone, Coleman & Spalart 2010. I have **not** verified that it has such a case. If no off-row case exists, this check cannot be run.
- **Predicted by row family:**
  - Exactly unchanged: channel, pipe, open channel, Couette, rotating channel (the rule has no rotation term), free shear, sink.
  - Annulus: at most 2%, so essentially not repaired.
  - Couette-Poiseuille with a stress-free wall: friction down 1 to 3%. By their definitions these are the Cheng rows and, I infer, the CPQS rows (7 rows).
  - Other Couette-Poiseuille rows: from nil to large, depending on the stress ratio.
  - Curved channel: changes, not screened.
  - Injection rows: the form would apply; not solved (final check).
  - Whether any change goes toward the data is **unknown to me**.
- **Strongest argument against:**
  - It is the textbook nearest-wall mixing length, so no novelty.
  - At high Re it predicts a square-root slope constant of 0.40, while published values are 0.45 ± 0.15 and 0.48 ± 0.03 (from v2_supply_law; its judge says they give no bound).
  - At row Reynolds numbers much of the weak-wall layer may be damped, with an A never calibrated at a frictionless wall.
  - The viscosity is still zero at interior zeros, so ledger 144 stays false.

**CANDIDATE 2: eddy-averaged stress**
- **Mechanism:** an eddy at distance d reaches from the wall to 2d, so its strength and size use the mean |τ| over that span: ν_t = l √T.
- **Merit:** no constant, and unchanged where the stress keeps one sign across the span.
- **Kill:** at the channel centre T = τ_w/2, so l = κh(1/2)^p = 0.26 h. The committed needed length is about 0.12 h (up to y/h 0.9). ν_t comes out near 0.18 u_τ h, more than twice the simulated value (the latter from memory).

**CANDIDATE 3: additive wall populations**
- **Mechanism:** each wall's eddies carry that wall's u_τ, and their stresses add.
- **Kill:** the far wall's eddy does not vanish at the near wall unless a new shape function is added. That breaks the wall behaviour (R7) and the log law.

**CANDIDATE 4: exchange across the zero**
- **Test:** I imposed ν_t ≥ 0.07 u_τ (gap/2) over the middle 60% of the gap. This stands for any finite cross-exchange, carried or non-local.
- **Result:** annulus inner C_f −2.6% to +2.8%, outer at most 0.3%; channel U_b⁺ −0.25%.
- **Reading:** exchange of this size is not what would move the annulus by more than a few per cent. Other sizes and shapes were not tested.

**RANKING:** 1 only. It can move about 7 rows by 1 to 3%, and possibly a few weak-wall values by more. 2 to 4 are not proposals.

**What is missing for the annulus:** a reason, from the equations, for how transverse curvature changes the near-wall length. Today that is q = 0.352, fitted on the pipe. I have no candidate. I did not look at whether the annulus rows fail or which way.

**Register M: 40** (formula × flow).
- First difference screen: 20.
- Low-Re stress-free cases: 4.
- Code cross-check: 3.
- Viscosity floor: 8.
- Paper checks: 5 (eddy average, additive, harmonic, a running-maximum stress factor I dropped, square-root slope).

The row guard cleared every script solve; the nearest was 7.8% from a row. Please enter these in `versions.md`.

**Seen**
- Version 1 statement, §0 to §2.3.
- Ledger rows 1 to 31 (in part) and 140 to 146.
- SPEC §3 and parts of §9.
- The supply law with its audit, `what_a_rule_needs` §1 to §6, three judge reports (direction5, stress_plan, direction6).
- D5 to D7, D37, D52 (in part).
- The head of `principle_failure_map.md`, which shows **older version errors** on Couette, open channel, boundary layer and jets.
- Published S-A counts quoted in judge reports; the top of `versions.md`.
- Row inputs only, from `frozen_inputs.json`.
- The annulus and Zhang 2024 data READMEs, plus Zhang's file header.

**Not opened:** scores, run pages, the forbidden data directories, sealed files.

**Not checked:** `prior_art.md`, `novelty.md`, the supplements to the judge reports, limits in `bands.md`, curved channel, Johnstone's contents, and any novelty search beyond one query.

Nothing in the repository changed. Scripts are in `/tmp/claude-0/s/755704392552/scratchpad/inv.pLQSTy/`.

**PAPERS**
- [Johnstone, Coleman & Spalart 2010, JFM 643](https://eprints.soton.ac.uk/71722/1/the_resilience_of_the_logarithmic_law_to_pressure_gradient_evidence_from_direct_numerical_simulation.pdf): found by search, not read.
- Coleman et al. 2017 (zero mean skin friction): a row source, not opened.
- Stratford 1959 and Knopp 2022: second-hand through the repository.


---
*Added by the coordinator, 2026-12-23:* candidate 1 is **UNSOUND** by its [judge](../judge/v2_every_wall_limits.md): Results 32 and 43 had tested a close relative with the same outcome. Its check isn't run.
