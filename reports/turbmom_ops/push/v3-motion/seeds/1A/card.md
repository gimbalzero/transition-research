# Card 1A: stirred-flat staircase (Aelfwen)

**Core.** As viscosity goes to zero, x-averaged roll cells in wall flow have uniform streamwise vorticity inside closed streamlines, with their strength set at the rim. False if conditionally averaged large rolls do not flatten as Re_tau grows.
**Picture.** Cream in a cup: zones stirred flat, shear left in sheets and jets.

**Exact (steady, x-averaged; f = wave force).** Around a streamline nu oint dw/dn ds + oint f.dl = 0. With f=0 and nu->0: w=F(psi), U=G(psi), then F,G constant. Spinning (M=U-2*Om*y): M=G(psi), w=F(psi)+2*Om*G'(psi)*y.

## Forms (no constant is set by any flow)
**F1, viscous sheets (algebra).** Thickness (nu h/V)^0.5, so dU+ ~ (h+)^0.5 for V~u_tau. No logarithm.
**F2, stirred cells + neutral wave on each sheet (PDEs; essentially Montemuro et al.).** Rolls Re^-1/2, sheets Re^-1/4, neutral mode, critical layer drives rolls. My reading of their orders: stress across a sheet is O(Re^-3/4) in their u_tau units, where the momentum balance needs O(1). That is Re^1/4 above laminar. I saw no momentum budget (searched, not read whole).
**F3, breathing sheets (best).** Drop "each wave neutral": billows grow and break, rolls resharpen.
- Zone n: w, M uniform (unknowns w_n, M_n, h_n, width L_n, shape).
- Sheet n: Navier-Stokes for a layer with jump dM under the roll's strain g=V/h, run to a statistical state. Outputs: stress tau=C dM^2, thickness D dM/g, push and drag on the rim.
- Conditions: tau_n + jet flux = stress at that height (gives dM); push = drag on rim (gives V=B dM); thickness from the sheet.
- Then C, B, D are computed, nu drops out, dM+ is the same at every level, U+ = ln(y+)/kappa + const with kappa = ln r /dM+.
- Count per zone: unknowns dM, V, thickness, width (w follows from V), 3 conditions (momentum, rim push, thickness). Width, ratio r and shape are free.
- Price: Batchelor's "core speed^2 = rim mean square" (viscous rim) no longer sets the rim.
**F4, nested sheets (sketch).** Each sheet hosts a smaller staircase. If the jump u_tau survives, delta+ -> sqrt(delta+) per generation: 3, 4, 5 generations at y+ 180, 5000, 1e5. Unverified.

## Energy, one F1/F2 cell (jumps ~u_tau, R=Vh/nu)
Streak: gets O(1) from stress work; loses R^-1/2 as heat. Neutral wave: stress zero at leading order; feeds roll. Roll: gets and burns R^-1 (R^-1/2 at a wall). Sheets: burn R^-1/2.
The O(1) supply has no taker. Viscous sheets carrying u_tau need delta+ = dU+; instead y^2<grad u^2>/u_tau^2 grows as (y+)^1/2 (F1) or Re^1/4 (F2), not y+. **Ealhswith's stack balance reaches them.** F3 is outside it only because fine motion differs with height.

**Toy** (toy_cell.py; prescribed cell, U a stirred scalar): core spread 0.18, 0.03, 0.001, 0.000 at Pe 100..6400; flux ~ Pe^0.50-0.52 (at 6400 grids differ 4.6%), in side jets at mid-height.

## Open choices
| choice | status |
|---|---|
| zone vorticity, momentum; push measure | forced (circulation identity) |
| rim strength | F2: forced; F3: by sheet solve |
| which wave, length, branch, amplitude, phase speed | F3: replaced by the sheet's statistics; F2: length and branch free |
| frame; spin | forced (Galilean; same equations) |
| sheet solve box, run length | numerical; may not stop (billow pairing) |
| cell shape, width, tiling, pressure jump across sheet | FREE |
| height ratio r | FREE (matching is satisfied for any r, not shown otherwise) |
| first cell, wall constant in the log | open: needs a wall-zone solve |
| channel middle | open |
| steadiness | F3: statistical, chosen to carry stress |

## Limits
Laminar: no rolls or sheets. No jump, no stress. Uniform speed shifts M only. Logarithm from equal jumps; slope NOT an output (r free). Spin: inside zones dU/dy=2 Om. Couette, channel, pipe: same equations. 2-D/3-D: cells no longer infinite in x; not worked out. Plain shear sets nothing.

**Finer motion.** Heat is made inside sheets; sheet Reynolds number grows like y+. Zones hold none at leading order.

**Surprising prediction.** In conditionally averaged large rolls, streamwise vorticity and U-2 Om y are flat inside, and zone mid-height flux sits in narrow jets. Eddy-viscosity models give broad smooth rolls. Needs DNS fields.

**Kills.** F3: the strained layer's C depends on Re or box, or D/B>=1 (sheets fill zones). F2: flux integral on its fields is O(Re^-3/4). Core: interior vorticity gradient does not decay with Re_tau, or waves' circulation inside zones is of order V^2/h.

**Cost (estimates).** F2 flux integral: under 1 core h. F3 sheet: 1e3 core h a case, 3e3 with box checks; channel at 180 and 5000 then seconds if C is Re-free, else a sheet solve per level (tens of times more at 5000).

**Weakest point.** A piece of turbulence inside the object carries the stress, and r is free, so no slope comes out. If a number computed in a sheet solve counts as a simulation's number, rule 3 bars F3.

**Nearest work.** Montemuro, White, Klewicki, Chini, arXiv 2006.15801 (opened in part). Batchelor 1956, Rhines and Young 1983 (cited through it, not opened).

## Forms tried: 6
F1 (no log); F2 (stress too small); F3 (held); F4 (sketch); F5 steady cat's-eye billows (carry no mean stress); F6 rolls at R=O(1) (not stirred flat).

## Comparisons with known values, as they happened
- F1 jump ~ (y+)^0.5 against "a few u_tau, Re-free" (quoted in Montemuro): differs.
- F2 sheet Re^-1/4 against measured Re_tau^-1/2 (same paper; they offer -7/16): differs.
- Spin slope 2 Om against the observed plateau (my memory): same. Derived, not used to choose.
- Steering: wanting a logarithm pushed me to F3. Carrying the stress is an exact demand; Re-free C is an assumption.

Aelfwen
