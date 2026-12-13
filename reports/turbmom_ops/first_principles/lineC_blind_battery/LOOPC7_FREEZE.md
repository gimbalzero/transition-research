# LOOPC7 freeze: flow 6, developed shear flow through a contraction (shear plus streamwise plane strain, HOM26)

Line C sandbox, 2026-12-13. Screen-grade. Model, numerics, scoring and what has been seen: sections 0 to 5 of
`LOOPC2_FREEZE.md`. Written and pushed before any solver exists and before the stresses are opened.

Sreenivasan (1985): uniformly sheared turbulence, developed over 7.6 tunnel heights, enters a two-dimensional
contraction (the height `h` along the shear stays constant, so the width `x3` contracts). Cases a (final
contraction 1.4) and b (2.6). On the centreline `A = [[alpha, S, 0], [0, 0, 0], [0, 0, -alpha]]`, with
`alpha = dUc/dx1` and `S = dU1/dx2`.

- Mean-flow inputs from the files (columns 1 to 3 only): `x1/h`, `Uc/Uco`, `S/So`, linear between stations, so
  `alpha` is piecewise constant; time in units of `1/So`: `d(So t) = Go d(x1/h) / (Uc/Uco)`,
  `alpha/So = d(Uc/Uco)/d(x1/h) / Go`, `Go = So h / Uco`. From the sheets: `h = 0.305 m` (the HOM21 tunnel, which
  the HOM26 sheet says is essentially the same), `So = 39 /s`, `Uco = 10.86 m/s` (a); `36 /s`, `10.31 m/s` (b).
  So `Go = 1.095` (a) and `1.065` (b). Assumption named: `h` is taken from the HOM21 sheet.
- Initial state: the model's own long-time straight-shear state (spin-up over total shear 40 at `s = 0.45`), placed
  at the first station of each file. Upstream of `x1/h = 7.6` the files' own `Uc` and `S` are used like everywhere
  else.
- **Carried rate (primary; the LOOP11/LOOP12 reading with no new constant):** the eddies keep the rate they had in
  the developed shear, `sigma0 = 0.45 So`, constant in time through the contraction.
- **Local rate (second verdict):** `sigma0 = 0.45 S(x)`, following the falling shear.
- Rule E is not available (the files hold no dissipation).
- Scored, stations with `x1/h >= 7.6`: `u1^2/q^2`, `u2^2/q^2`, `u3^2/q^2`, `-u1u2/q^2`.
- Response quantities (K2): `-u1u2/q^2` and `(u1^2 - u2^2)/q^2`, from the first scored station to the last.
- Verdict per case and per rate; the flow counts as passed for a rate only if both cases pass.
- Limits stated in advance: the sheet warns of inconsistencies in the published shear-stress plots; the mean strain
  on the centreline is used although `alpha` cannot be uniform across a sheared stream; the entry state is the
  model's, not the measured one.
