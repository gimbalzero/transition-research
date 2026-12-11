# Discriminator HUNT report: ledger assumption #1 (gradient diffusion of k), stored verbatim

Requested by the parent at commit 9a84fb4 (2026-12-11). The agent's scratch scripts are committed unchanged except
for repository-relative paths, as validation/turbmom_hunt1_{lm,bl,cou,pipe,ml}.py with logs. All five replay OK
(tools/verify_logs.py at b8683a8).

---

DISCRIMINATOR REPORT  mode=HUNT  commit=9a84fb4
ASSUMPTION: ledger #1. Turbulent energy is carried by gradient diffusion, flux q_GD = -(ν_t/σ_k) dk/dy with σ_k = 1, where ν_t = -uv/(dU/dy) from the same DNS.

METHOD: I computed the measured flux q = <vk'> + <pv> by integrating the published transport (turbulent plus pressure transport) from the wall. For Couette and pipe I integrated from the centreline instead, where q = 0 by symmetry. My metric is r = q_GD/q_meas: σ_k = 1 needs r = 1, and r = 1/σ_eff. Scripts are in /tmp/claude-0/s/755704392552/scratchpad/{lm,bl,cou,pipe,ml}.py. All reductions are data only.

ANOMALIES (ranked by size relative to uncertainty)
1. Couette core: gradient diffusion carries 2 to 2.8 times too much energy. Data: data/couette_dns/coue{258,507,986}.dat plus data/wall_budget_dns/couette_pirozzoli/excess_*.csv. Transport T = -(P-ε), viscous diffusion is below 1% in the core, and q(y) = ∫_y^h T dy. At Re_τ 989, r = 1.57, 2.04, 2.45, 2.70, 2.80 at y/h = 0.6, 0.7, 0.8, 0.9, 0.95; Re_τ 509 gives the same picture (1.37 to 2.55). At Re_τ 258, r is 0.7 to 1.4, so the excess grows with Re. The predicted transport divergence is also off: gradient diffusion puts the export-to-import zero crossing at y/h 0.70, the DNS has it at 0.53. Uncertainty: thinning changes q by under 3%. Integrating from the wall leaves a mismatch of 0.024 at the centre (about 7% of q). I allow about 10% for an offset in the digitised curve. Total about ±15%, so the deviation is 7σ or more. Total DNS k falls from the wall into the core (5.49 to 4.46 between y/h 0.1 and 0.95), so this is not counter-gradient transport. Physics: the core rollers carry energy with a flux far below what the large core ν_t implies. Momentum mixing and energy mixing decouple there, so σ_eff ≈ 2.5.
2. Edge of the ZPG boundary layer: gradient diffusion carries too little. Data: Schlatter–Örlü bud_{1410,4060} with bl_dns/vel_*; Sillero Re_θ 4000 and 6500. For Sillero, the flux built directly from the triple moments (u2v+v3+w2v)/2 + <pv> matches the integrated flux to within 4–12%. r = 0.80 at y/δ99 0.5, 0.66 at 0.7, 0.55–0.61 at 1.0 and 0.28–0.52 at 1.2, consistent across all four profiles. Measured with the direct flux, r at δ99 is 0.63. Uncertainty is about ±0.06 (spread between datasets and between the two flux routes), so this is a 6σ deviation. In the outer layer <pv> is -0.25 to -0.27 times <vk>, which is not Lumley's -0.4. Physics: the edge is intermittent and large bulges carry energy across the superlayer, which a local gradient does not represent.
3. Channel outer layer and centreline: gradient diffusion carries too little. Data: Lee–Moser 1000 and 5200 (channel_lee_moser) and Hoyas–Jiménez 550, 950 and 2000 (channel_dns/*.kbal). For Lee–Moser, r is 0.82–0.92 at y/h 0.1–0.4, falls to 0.74–0.76 by 0.8–0.9, and is 0.68–0.74 at 0.98. At the centreline the gradient-diffusion transport is 0.68–0.74 of the measured value. Hoyas–Jiménez gives 0.72–0.85 at 0.9. The flux closes at the centreline to under 1%. The spread between the two DNS codes is about ±0.08, so this is a 3σ deviation. The deviation runs opposite to anomaly 1, so σ_eff is about 0.75 here and about 2.5 in the Couette core. No single σ_k fits both, and there is about a factor 3.5 between them. That is the decisive part of this HUNT.
4. Near-wall counter-gradient sliver and buffer region (Lee–Moser): q and q_GD have opposite signs at y+ 15–19, between the zero of the flux (y+ 15.2–17.7) and the peak of k (y+ 17.4–18.7). For y+ < 10, gradient diffusion gives only 0.1–0.6 of the flux. The DNS precision there is under 1%, but viscous diffusion dominates in that region, so the effect on momentum is probably small.
5. Mixing-layer edges (Mehta 1991, SHL02_C01, r = 0.5, x = 236–267 cm). This is a component-only check: -<u²v> against ν_t d<u²>/dζ, because v³ and w²v are not available. The ratio is 1.1–1.6 in the core (absolute level depends on an unresolved Uo normalisation) and drops to 0.2–0.5 at |ζ| > 1.5. The free-stream noise floor of uv contaminates ν_t there. Low confidence: about 2σ at most.

Pipe (pipe_pirozzoli2021 ratio_*.csv): inconclusive. Integrated from the axis, r is 0.82–0.95 at y/R 0.9 and 1.0–1.4 at y/R 0.5. However, the reconstruction gives a flux toward the wall at y/R ≤ 0.3, which disagrees in sign with the channel and boundary layer. A bias of about 0.05 in the digitised P/D shifts T by about 5e-4, so this dataset cannot separate anything.

VERDICT ON THE ASSUMPTION: it fails, and the failure differs from flow to flow. With the DNS ν_t, σ_k = 1 is good to 10–15% only in log layers (y/h 0.05–0.4). In the outer region, σ_eff is about 0.6–0.75 in the channel and boundary layer and about 2.5 in the Couette core. The ledger entry "DNS active energy rises into the Couette core" refers to active energy. Total DNS k does not rise into the Couette core.

RESIDUAL AMBIGUITY: r tests the flux against the DNS ν_t, not against the model's ν_t. Whether the Couette excess of anomaly 1 matters for drag depends on the model's own core ν_t, and this reduction does not test that. There is no second Couette DNS with a transport budget, so anomaly 1 rests on a single digitised figure. A Couette DNS with a tabulated k budget (for example a Lee–Moser Couette budget, if one exists) would remove that limit. Pipe needs the tabulated budgets, not figure ratios.

SEEN: all numbers above. They come from running python3 on lm.py, bl.py (Sillero column indices corrected), cou.py (thinning 1 and 2), pipe.py (thinning 1 and 2) and ml.py in the scratchpad, plus an inline Hoyas–Jiménez check (prof interpolated onto the kbal grid). I also read validation/turbmom_midlayer_budget_trends.log.

NOT CHECKED: Kitsios APG (only ε is committed, no transport columns); El Khoury pipe (no transport columns); wakes and jets (no triple moments committed); open channel; derivation entries D7/D35/D36 and the judge reports.

---
## Parent reply
- Accepted into the ledger as a break of #1. Scope: this is the one-constant gradient-diffusion form, tested
  against the DNS ν_t. It is not evidence against every transport model.
- The Couette anomaly rests on one digitised budget figure. It must be confirmed on a tabulated Couette budget
  before any derivation relies on it.
- Not yet resolved: whether the core needs the energy flux decoupled from the momentum ν_t. Under paper first, that
  would start as a derivation, not a new σ_k.

## Parent follow-up (2026-12-11): the Couette anomaly is NOT confirmed by a second source

A tabulated Couette budget from a second group was obtained: Hoyas & Oberlack (2024), Re_τ ≈ 2000, CC BY 4.0, in
`data/couette_budget_hoyas2024/`. It was reduced in `validation/turbmom_hunt1_couette_ho2000.py` (log committed).
The transport is taken directly from the tabulated triple-correlation and pressure-diffusion columns.

| y/h | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|---|---|---|---|---|
| r = q_GD/q_meas (flux from centreline) | 0.26 | 0.30 | 0.39 | 0.51 | 0.65 | 0.80 | 0.98 | 1.16 | 1.20 |

- **The direction is opposite to anomaly 1.** Gradient diffusion carries too little over y/h 0.2–0.7 (r 0.26–0.8),
  not 2–2.8 times too much, and it is about right to 20% at y/h 0.8–0.95. Integrating from the wall gives the same
  picture (r 0.22–0.84).
- **The reduction route is not the cause.** Using the digitised source's route, T = −(P − ε), on the tabulated
  budget changes r by at most 0.12.
- **The two DNS agree on q_GD and disagree on the measured flux.** At y/h 0.5, q_GD is 0.39 in both, but the
  measured flux is 0.33 (Pirozzoli, Re_τ 989, digitised) against 0.77 (Hoyas–Oberlack, Re_τ 2013, tabulated). A
  Reynolds-number effect cannot be excluded. But the digitised reduction's trend (r rising with Re) would predict
  r ≥ 2.5 at 2000, and the tabulated data give 0.5. A bias in the digitised excess curve is the more likely cause.
- **Limits of this source.** The tabulated k budget closes only to 14% of ε in the core (max |P − ε + T + V|/ε
  over y/h 0.3–0.9). The flux integrated from the wall misses zero at the centreline by 8% of its maximum. There is
  one Reynolds number.
- **A notation slip in the report above.** r = q_GD/q_meas equals σ_eff (not 1/σ_eff). The report's σ_eff values
  are consistent with r = σ_eff, so only the definition line is wrong. On this reading, the tabulated Couette
  core has σ_eff ≈ 0.3–0.8 over y/h 0.2–0.7. That is the same sign as the channel and BL outer layers (0.6–0.75).

**Revised reading:** the claim that "no single σ_k fits because the departure has opposite signs" is withdrawn.
What survives:
- One-constant gradient diffusion with the momentum ν_t under-carries energy away from the log layer, in the channel
  outer layer, at the BL edge and in the Couette mid-gap at Re_τ 2000.
- The size varies: σ_eff is 0.3–0.8.
- The anomaly-1 Couette numbers (Pirozzoli, digitised) are not reliable for this purpose.

## Follow-up 2 (parent, 2026-12-11): the Couette anomaly on tabulated Lee–Moser budgets at Re_τ 501 (pre-registered)
Prompted by the R101 audit (judge/R101_audit.md finding 1): R101 tested the digitised Pirozzoli ε only through
Λ ∝ ε^−¼, so it cannot say whether the digitised P − ε (on which the HUNT anomaly rests) is right. Lee & Moser
(data/couette_dns_lee_moser2018/) tabulate P, ε and the turbulent and pressure transport at Re_τ 501, matched to
Pirozzoli 509. Written before any of these quantities was computed from the LM files.
- **Assumption tested:** ledger #1 (gradient diffusion of k, σ_k = 1) in the Couette core; diagnostic only.
- **Quantities:** (a) y⁺(P − ε) from LM against Pirozzoli-509's digitised `excess_507.csv`; (b) r = q_GD/q_meas
  (r = σ_eff) on LM, with the flux from the tabulated transport and, separately, from the residual −(P − ε)
  (the route used on Pirozzoli), both integrated from the centre, as in `turbmom_hunt1_couette_ho2000.py`.
- **Prediction if the digitised source is right (anomaly real at Re_τ ≈ 500):** LM r(residual route) ≈ Pirozzoli-509's
  1.37 / 1.74 / 2.15 / 2.32 / 2.55 at y/h 0.6 / 0.7 / 0.8 / 0.9 / 0.95 (`turbmom_hunt1_cou.log`:32-36), within about
  ±0.3, and y⁺(P − ε) agreeing within the digitisation error.
- **Prediction if the anomaly is a digitisation artefact:** LM r ≲ 1.2 at y/h 0.6–0.95 on both routes (the HO 2000
  pattern, 0.65–1.20), and a visible y⁺(P − ε) mismatch in the core.
- Neither outcome changes a rule; the result updates ledger #1's Couette row only.

### Follow-up 2 result (validation/turbmom_hunt1_couette_lm501.py + .log, verify_logs OK)
r = q_GD/q_meas (= σ_eff), flux from the centre, LM 100π / 20π, tabulated-transport route (the residual route
agrees within 0.03):

| y/h | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|---|---|
| LM 501, 100π | 1.05 | 1.40 | 1.83 | 2.29 | 2.67 | 2.82 |
| LM 503, 20π | 1.03 | 1.36 | 1.77 | 2.20 | 2.59 | 2.66 |
| Pirozzoli 509 (digitised) | – | 1.37 | 1.74 | 2.15 | 2.32 | 2.55 |
| Hoyas–Oberlack 1975 (tabulated) | 0.51 | 0.65 | 0.80 | 0.97 | 1.16 | 1.20 |

- **The pre-registered "digitised source right" prediction holds** (LM within 0.3 of Pirozzoli at every station).
  The Couette anomaly is real at Re_τ ≈ 500. The withdrawal recorded in follow-up 1 is reversed: it rested on the
  assumption that the digitised source was unreliable, which a tabulated, closed budget now contradicts.
- Pointwise y⁺(P − ε) differs between LM and the digitised curve by up to a factor 2 near its zero crossing (y/h
  0.2–0.5, where it is small) and by 10–17% at y/h 0.7–0.95; the integrated flux, which r uses, agrees.
- Resolution: stride-2 thinning changes r by at most 0.6%.
- Open: at Re_τ 1975 the Hoyas–Oberlack budget gives σ_eff ≤ 1.2. Whether σ_eff in the Couette core falls with Re
  or the HO budget (which closes only to 14% in the core) is the outlier is not separated, the same open question
  as R100/R101 for the core length. Both anomalies (core length excess, σ_eff > 1) appear together at 500 and are
  weak together on HO 2000.
- My earlier statement to the owner that the Couette anomaly was withdrawn was wrong; it is reinstated at Re_τ ≈ 500.
