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
