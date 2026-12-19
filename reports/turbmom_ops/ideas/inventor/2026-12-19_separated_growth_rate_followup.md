# Inventor follow-up: separated-layer growth rate

Base commit is ebbcac5. Every number is screen-grade. I edited nothing in the repository and used no vault or held-out data.

**Answers:**
- **Re-check (1):** C5 (pressure-supported stress) is dead.
- **Re-check (2):** the state at the first window station does predict growth. That is a YES on the frozen bar, against my prediction of NO.

I froze both predictions in `PREDICTIONS.txt` addendum 7 at 04:10 UTC, before I wrote either script. The results are appended as addendum 8.

**Where the files are:** everything is in `/tmp/claude-0/s/755704392552/scratchpad/inventor_sep_rate/`. The new files are:
- `screen8.py` and `screen8.log`
- `screen8_posthoc.log`, made by an inline script run after the verdict and labelled post hoc
- `screens_tau.py`, which is `screens.py` with one line changed so each station also returns −uv_pk/ΔU²
- `screen9.py` and `screen9.log`

Each script runs as `OMP_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I <script> /home/user/transition-research`.

## (1) C5 on the Uzun hump, using the pressure in the columns file
- **Frozen:** dead if σ_p ≤ 0.002. I predicted dead (P 0.8).
- **Result: DEAD.** The median σ_p over the window is −0.00112.
- **This re-check was not independent.** The wall-point `p` in `columns_retheta5000.csv` is the wall C_p file to r = 1.0000 (it is p/p∞, with slope 0.00700). So both readings use the same pressure data. The difference from my earlier −0.0004 comes from differentiating on the station grid rather than the C_p grid.
- **Post hoc, run after the verdict, and the stronger evidence against C5:** the pressure gradient changes sign inside the window, and the growth goes the opposite way to what C5 needs.

| Part of window (ξ/L_b) | Pressure gradient | Mean σ_p | l_pk growth vs closure's own rate |
|---|---|---|---|
| 0.10–0.43 | favourable | −0.0041 | 1.99× (14 stations) |
| 0.43–0.75 | strongly adverse | +0.0210 | 1.02× (14 stations) |

  Within one flow, the stress that pressure must support goes with slower growth, not faster. A mean-momentum pressure-support mechanism (C5) is excluded on committed data, at least in the forms examined.

## (2) State at the first window station against the growth ratio
- **Frozen:** YES if either Spearman correlation is ≥ +0.5 over n 33. I predicted NO (P(YES) 0.35).
- **Result: YES.**

| Set | n | Spearman with ρ_uv (first station) | Spearman with τ* = −uv_pk/ΔU² (first station) |
|---|---|---|---|
| all | 33 | +0.57 (p 6e-4) | **+0.72 (p 3e-6)** |
| non-Xiao | 12 | +0.67 | +0.82 |
| Xiao main bubbles | 21 | +0.78 | +0.35 |

- **Limits:**
  - **Not yet "upstream":** the first window station sits at ξ/L_b 0.10–0.30. That is already inside the separated layer, not upstream of detachment. So the result shows the layer's stress level is set early. It does not prove the level is inherited from the boundary layer that arrives at separation.
  - **Not single-valued:**
    - The converging-diverging channel has ρ_uv 0.89 at a ratio of 0.95.
    - The Gaussian bump has τ* 0.0076 at a ratio of 0.79, against D&S at 0.0066 and 1.02.
    - The curved step (τ* 0.0099, ratio 2.29) and the hump (0.013, ratio 1.5–1.7) are out of order.
    - Some of the correlation may be the layer's own early growth rather than an input.
- **The deciding screen, not run:** the same two quantities at the last station upstream of x_s, where there is no separated layer yet.
  - **Predicted:** ρ_uv upstream still separates the groups. APG-conditioned boundary layers before smooth separations should have ρ above about 0.5, sharp-lip zero-pressure-gradient layers about 0.45, and thin-bubble cases low.
  - **Kill bar:** Spearman below +0.5 over n 33 means "set early in the layer", not "inherited".

## What the two answers mean for the foundation question
Together they move the evidence toward the turbulence state the layer carries and away from the local mean flow and pressure field.
- C5 was the last mean-momentum candidate that separated the core five. It fails within a single flow, so no local mean-flow or pressure quantity examined so far sets the rate. In total these are ten forms: C1–C9 plus the frame check.
- What does predict the rate is the layer's stress level per ΔU², and its stress-to-energy correlation, fixed within the first 10–30% of the bubble.

If the upstream screen above also passes, the rate is an inherited memory of the arriving boundary layer. A closure that sees only the local mean flow then cannot supply it. It would need either:
- a transported quantity carrying the turbulence state through detachment, which runs into the judged streamline-lag and relaxation negatives (Results 14, 15, 41, 48, 50), so it would have to be a new form of those, not a variant; or
- a declared non-local quantity read at the detachment line, such as the stress level of the arriving layer, which is defined only where a detachment set exists (the C2 field form) and carries the R11 identity risk already noted.

If the upstream screen fails, the stress level is set inside the young layer by something not yet identified, and the question stays open.

Either way, the evidence now argues against closing separated layers with a purely algebraic length built from the local mean flow. Whether to accept that is the owner's change-of-foundation decision.
