# Inventor upstream screen: separated-layer growth rate

**The answer is "set early in the layer", not "inherited".** My own prediction (inherited, probability 0.5) failed. Every number is screen-grade, from commit ebbcac5. I edited nothing in the repository and used no vault or held-out data.

**What was frozen first.** Addendum 9 of `PREDICTIONS.txt` was written at 04:12 UTC, before the script. It fixed four things:
- **Station:** the last committed station strictly upstream of x_s, from the wall up to the U maximum.
- **Quantities:** ρ_uv at the −uv peak, and τ* = −uv_pk/U_e².
- **Dropping:** a flow with no such station is dropped, with no substitute station.
- **Bar:** inherited if either Spearman correlation with the growth ratio is ≥ +0.5.

The result is appended as addendum 10.

**Files** (all in `/tmp/claude-0/s/755704392552/scratchpad/inventor_sep_rate/`): `screen10.py` and `screen10.log`. Run with `OMP_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I screen10.py /home/user/transition-research`.

## n used: 12 of 33
- **Dropped: all 21 Xiao main bubbles.** Their first derived column is the grid column nearest x_sep. It sits −0.0054 to +0.0057 H from x_sep, within half the 0.011 H wall-line spacing. So it is the separation column itself, not an upstream station.
- The script flagged 14 of these as numerically just below x_sep. They stayed dropped under the frozen rule.
- To include Xiao, its columns would need to be re-extracted upstream from the source zip, which is outside the repository.

## Result
**Spearman correlations with the growth ratio, n 12:**
- ρ_uv upstream: **+0.33** (p 0.30)
- τ* upstream: **+0.34** (p 0.29)

Both are below the +0.5 bar, so the frozen verdict is **SET EARLY IN THE LAYER**.

**Per-flow values:**

| Flow | Growth ratio | Upstream station x | ρ_uv upstream | τ* upstream |
|---|---|---|---|---|
| D&S α0 | 1.02 | −1 H | 0.357 | 0.00112 |
| D&S α6 | 1.06 | −1 H | 0.344 | 0.00112 |
| hump PIV | 1.72 | 0.660 c | 0.858 | 0.00408 |
| curved step | 2.29 | 0.795 H | 0.876 | 0.00381 |
| Krank hill 10595 | 2.21 | 0.05 H | 0.245 | 0.00500 |
| Krank hill 5600 | 2.07 | 0.05 H | 0.414 | 0.01135 |
| Uzun hump | 1.51 | 0.650 c | 0.875 | 0.00562 |
| Coleman A / B / C | 0.56 / 0.52 / 0.29 | just upstream of x_s | 0.25 / 0.33 / 0.30 | 0.0034–0.0039 |
| Gaussian bump | 0.79 | 0.1015 L | 0.563 | 0.00604 |
| conv-div | 0.95 | 5.760 h | 0.878 | 0.00190 |

## Limits
- **Low power:** n 12 can only detect a strong correlation.
- **D&S profile:** the D&S station at x/H −1 has no point below y_H 1.1, so its peak is an outer-layer value.
- **Mixed peaks:** in the resolved LES/DNS profiles the upstream −uv maximum can be the near-wall peak. So ρ_up mixes inner and outer peaks across flows.

**This part holds whatever the statistic says.** The Krank hill crest layers are thin, accelerated and low in ρ (0.25 and 0.41), yet they feed the fastest-growing separated layers (2.2 and 2.1). By contrast:
- The zero-pressure-gradient D&S layer (ρ 0.34–0.36) feeds a ratio of 1.0.
- The adverse-pressure-gradient hump and curved-step layers (ρ 0.86–0.88) feed 1.5–2.3.
- The conv-div layer (ρ 0.88) feeds 0.95.

No upstream state in these two measures orders the growth.

## What this means for the foundation question
Taken with the earlier screens, the evidence now reads:
- **(a)** No local mean-flow or pressure quantity tested sets the rate. Ten forms were tested, and C5 is excluded even within a single flow.
- **(b)** The layer's stress level per ΔU² is fixed within the first 10–30% of the bubble, and it predicts the growth (Spearman +0.72, n 33).
- **(c)** That level is not inherited from the arriving boundary layer, at least by these two measures on 12 flows.

So the cause lies in how the young separated layer develops, between detachment and about 0.1–0.3 of the bubble length. That rules out a memory variable carried through detachment from upstream as the fix, which is welcome given the lag and relaxation negatives (Results 14, 15, 41, 48, 50). It does not yet favour any algebraic quantity either.

**The next decisive screen** looks at the near-detachment geometry and flow over ξ/L_b 0–0.1. It would test the detachment angle relative to the downstream wall and the near-field shear-layer roll-up. The data needed:
- the dense columns in the Uzun hump, Gaussian bump, conv-div and Bentaleb curved step;
- Xiao, if its columns are re-extracted upstream from the source.

**The foundation call stays open.** A transported quantity is not yet required, because the decisive physics is local to the young layer. But no algebraic candidate for it has been found.
