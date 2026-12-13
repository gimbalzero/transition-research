# Line D (theory) report: INTERIM at session hand-over, 2026-12-13

Everything is screen-grade. Two of three questions are answered; the third is written up but two of its runs had not
finished. `HANDOVER.md` says what is left.

## Question 2, the factor of two: answered
- Derived: the response equation of Kaneda's theory carries a factor 2 (the derivative of the squared velocity in the
  pressure) that the 2003 paper's printed equations (21), (23) do not show. LOOP9's reduction was right.
- Frozen test LOOPD1: **PASS.** With the factor the reduction gives a Kolmogorov constant 1.722 (published 1.72);
  without it 1.367. Flux code checked against the EDQNM relation (2.746 against 2.76) and exact conservation.
- After the verdict: the kernel printed by Gotoh & Kaneda (2023) is exactly twice the reduced one at seven points.
- Correct values: `I = 1.187`, `K_o = 1.72`. LOOP13 used the right `I`.
- Limit: Kaneda (1981, 1986) and Kida & Goto (1997) could not be obtained.

## Question 3, prior art: answered as far as lawful copies allow
- Read in full: Van Slooten & Pope (1997, all 21 pages) and its 1998 sequel, Kassinos & Reynolds (1996, 1997),
  Mons, Cambon & Sagaut (2016), Zhu et al. (2019), Briard et al. (2016, 2018), Yoshida et al. (2003); most of
  Campos et al. (2016). **Weinstock (2013) is unread: no open copy, not in the Drive.**
- Found on paper: uniform-rate replacement is, at second moments, the same equation as a Rotta relaxation applied
  per wave-vector direction, which is what Weinstock's abstract describes. Replacement is not a new mechanism.
- None of the papers read chooses a rate by maximum growth, uses `n.R.n` as a rate, or tests the curved-shear or
  S-bend data. Models with no fitted constant already exist (Cambon school; growth rate 0.33 against 0.11 measured).
- Proposed ratings (for the prior-art agent to confirm): uniform replacement N1 (low confidence); maximum growth,
  the stress-projected rate, the S-bend test and the size-carrying version N2, nearest work not excluded. Nothing
  may be called new before Weinstock (2013) is read.

## Question 1, the replacement rate: derivation written, two tests unfinished
- (a) With a fixed rate the long-time state is a dominant-eigenvalue state. In the model the growth rate equals
  twice the shear-stress fraction, so maximum growth is a maximum-shear-stress rule and the 0.114 / 0.127 ceiling of
  the earlier loops is that maximum. An interior maximum exists only when the linear flow has no exponential growth
  (hence LOOP6's failure). Selection by competition would need about 145 shear times; the data have 10 to 30. So
  maximum growth is **not** what sets the rate in the data, and LOOP13's "0.45 emerged" is not support for it.
- (b) `3 n.R.n/q^2` is partly supported: the contraction is in the equations, the equal weighting of all straining
  modes is not. The factor that does follow was derived and frozen (LOOPD3).
- LOOPD2 (does LOOP4's rate equal the rate no other class can invade?): **not finished.**
- LOOPD3 (derived factor, straight shear and S-bend): **not finished; a self-check failed (2.3% against 2%), so its
  frozen verdict will be FAIL.** Partial numbers: the derived factor selects the same rate (0.45) and the same
  straight-shear stresses as LOOP4.

## Assumptions that broke
- LOOP9's untraced factor: the printed equation, not the reduction.
- LOOP11 step 2 (competition between sizes produces maximum growth): fails on time scale and on class conservation.
- LOOPD3 self-check K3: the 12 x 24 direction grid is not within 2% of the renewal solution.

## Next
Finish LOOPD2 and LOOPD3 and record them in `NOTES_D.md`; obtain and read Weinstock (2013); if the size-carrying line
continues, drop maximum growth and take the rate from the response time with `I = 1.187`.
