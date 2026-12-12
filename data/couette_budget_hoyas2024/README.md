# Plane Couette Reynolds-stress budgets at Re_τ ≈ 2000 (Hoyas & Oberlack 2024)

S. Hoyas and M. Oberlack (2024), *Turbulent Couette flow up to Re_τ = 2000*, J. Fluid Mech. 987, R9.
https://doi.org/10.1017/jfm.2024.369. Data: TU Darmstadt FDY DNS database,
https://www.fdy.tu-darmstadt.de/fdyresearch/dns/turbulent_couette_flow_up_to_re____2000/dns_couette_2.en.jsp,
released under CC BY 4.0 (cite the paper). Box 16π × 2 × 6π h, Re_τ = 1974.

Files are unchanged from the source: `Cou2000.16pi6pi.{uu,vv,ww,uv}.txt`. They give the full gap 0 ≤ y/h ≤ 2,
in wall units, with columns y/h, y⁺, dissipation, production, pressure-strain, pressure diffusion, turbulent
(triple-correlation) diffusion, viscous diffusion and balance. The k budget is half the sum of the uu, vv and ww
budgets. The matching mean and stress profiles are in `data/couette_dns/Cou2000.16pi.avg.txt`.
Downloaded 2026-12-11 for the HUNT #1 confirmation (`validation/turbmom_hunt1_couette_ho2000.py`).

## Known problems (data audit 2026-12-12, `reports/turbmom_ops/hoyas2000_budget_audit.md`)

- The uu file's y⁺ column implies Re_τ 2013. The other files give 1976, and the mean file gives 1975. The uu values themselves are in the same wall units as the rest (near-wall production and wall dissipation check). Use y/h × 1976, and apply **no** u_τ⁴ conversion.
- The uu production agrees with −2uv dU/dy from the mean file within 1–2% for y/h ≤ 0.25. It falls to 0.82 of that at y/h 0.5 and 0.60 at the centre. The uv production matches the mean file across the gap. The two cannot come from one steady sample. The paper's centreline slope Ψ favours the mean file (hypothesis).
- The vv and ww budgets do not close beyond y⁺ ≈ 40. ∫φ22 is exactly 2 × ∫ε22, and the pressure-strain trace is nonzero in the core. The uv T-diff column is inconsistent between the two halves.
- Usable: dissipation (all components, about ±5%, except the uu wall row); uv production; uu production for y/h ≤ 0.25; viscous diffusion. Not usable as evidence: the vv/ww pressure-strain and its trace, the uv T-diff column, the k-level transport in the core, and the uu production for y/h > 0.3.
