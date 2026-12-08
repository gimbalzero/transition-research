Concentric-annulus DNS (single-phase carrier flow) with the friction Reynolds number on each wall: two radius ratios at
Re_f = 2450 and one at Re_f = 3062, plus the plane-channel reference.

Source: T. Wang, C. Zhang & Y. Zhao, "Asymmetric particle transport in turbulent flows within concentric annular ducts",
J. Fluid Mech. 1037, A18 (2026), doi 10.1017/jfm.2026.11697; open version https://arxiv.org/abs/2605.26981 (v1, PDF
downloaded 2026-12-08). wang2026_cases.dat transcribes Table 1 (cases 1-6) and Table 3 (case 7, Appendix B) by hand from
the PDF text layer; no profiles are tabulated (they are in figures 2 and later).
Same group and solver as Zhao, Wang & Lyu, arXiv:2601.04590 (Re_b = 3000, M_b = 0.4), whose four Re_tau pairs are already
typed into validation/turbmom_annulus.py; these are DIFFERENT Reynolds numbers (Re_f = 2450 and 3062) and radius ratios
eta = 0.5 and 0.1, so they are additional held-out points.
Particle-laden runs (cases 3-6, 7) differ only in the particle phase; the carrier-flow Re_tau listed is the single
value the paper gives for each geometry (one-way coupling, volume fraction ~2e-5).

Columns: see the file header. Re_f is based on the bulk velocity and the HALF gap delta (same convention as the Re_b of
the existing annulus script), Re_tau,i/o = delta u_tau,i/o / nu on the inner (convex) and outer (concave) walls.
No zero-stress radius is given; for axial annular flow it follows from the exact balance tau(r) = -G r/2 + C/r with
the two wall stresses.
