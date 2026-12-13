# LOOPA4: the catalyst is the flow's own spectrum (derivation and freeze)

Sandbox line A, 2026-12-13 (resumed session). Screen-grade. Written and pushed before `fpA4_selfconsistent.py` is run
(the library `la_shear_sc.py` exists; it has not been run). **Not blind:** LOOPA2's and LOOPA3's numbers, the
Rogers-Moin medians, the HOM21/HOM22 values and the Tavoularis-Karnik values quoted in `prior_art_before.md` have all
been seen.

## Which assumption broke in LOOPA2/LOOPA3 (reading on paper, from committed numbers only)

The failures share one signature: the energy-containing eddies hold too much energy for the dissipation.
`S q^2/eps` is 19.5 in LOOPA2 (`eps/(S q^2)` = 0.0514) against about 9 to 11 measured (Tavoularis-Karnik
`S k/eps` = 4.6; Rogers-Moin 5.7), so `P/eps` = 1 + `lam S q^2/(2 eps)` = 2.47; in LOOPA3 the large eddies are too big
in shear units (`S L11,1/u1'` 7.5 against 3.9) and in dissipation units (`L eps/u'^3` 0.80 against 0.55). The stress
fractions are less wrong (`-uv/q^2` 0.127; `vv/q^2` 0.209 is +31% against the low-Reynolds-number DNS median but
inside the experimental values, 0.188 Tavoularis-Corrsin and 0.223 Tavoularis-Karnik; this is a reading, it does
not change LOOPA2's verdict).

The four candidates named in the task, checked against what the committed state shows:
- **Markov step (C1).** It sets `theta` the same way at every size; LOOPA1 showed it reproduces `K_o` in the
  inertial range. Nothing in it singles out the energy-containing range. Not identified as the broken one.
- **Self-similar ansatz.** The DNS and the Tavoularis-Corrsin experiment hold `S k/eps` near 5 over many strain
  units, so a self-similar state with `S q^2/eps` near 10 exists; the factor two is not an artefact of comparing a
  long-time state with a transient. (The HOM22 growth-rate procedure of LOOPA3 is a different matter: 2 or 3 points
  per file, one file with negative slope; that miss says as much about the frozen data procedure as about the model.)
- **Direction of daughters.** LOOP13 (isotropic daughters, forward only) also had too much energy, `S q^2/eps` 13.2,
  with too little growth; LOOPA2 (direction kept) 19.5. The direction memory may contribute; the data cannot
  separate it from the change in the size kernel made at the same time.
- **The triad transfer as used (C2).** This is the one that is **inconsistent with the model's own state**, which
  can be read from the committed LOOPA2 spectrum without any data: the ratio `phi` of the model's own spectrum to the
  Kolmogorov spectrum that C2 assumes for every catalyst is 1.02 to 1.10 above `kappa = 1` but 0.86, 0.62, 0.35,
  0.14, 0.04 at `kappa` = 0.54, 0.27, 0.14, 0.069, 0.034; 44% of the energy lies below `kappa = 0.3`. So exactly where
  the failure sits, the catalysts that C2 puts at sizes larger than the energy peak do not exist in the model's own
  flow, and the large eddies are moved about (in size and direction, mostly by small steps) by eddies that are not
  there. C2 was an approximation **beyond** the borrowed closure, whose transfer is quadratic: `E(q)` in the triad
  term is the flow's spectrum, not the inertial law.

So the broken assumption named here is **C2**, as a self-consistency defect. This is a reading, not a test; LOOPA4
tests the corrected statement.

## Corrected statement (no number fitted, nothing from shear data)

Exact inside the closure (LOOPA1 step 1): the catalyst factor in every triad exchange is the catalyst's energy
density `U(q)`. **C2' (replaces C2):** `U(q)` is the shell average of the model's own spectrum,
`E(q) = phi(q) K_o eps^(2/3) q^(-5/3)`, with `phi` determined by the solution itself; above the top bin
(`kappa > 1e3`) `phi = 1` (the analytic tail of LOOPA2); below the bottom bin `phi = 0`.

Retained, stated as assumptions (each could be wrong):
- C2'a. The catalyst is isotropic in direction and polarisation (only its shell-averaged energy enters).
- C2'b. The relaxation time `theta` keeps the inertial-range LRA form `eps^(-1/3)`-scaled (as in LOOPA2). Only the
  catalyst energy is made self-consistent, not the response function.
- C1, C3, C4 as in LOOPA2; the same exact rapid-distortion paths, triangle coefficients S, V, X and borrowed `K_o`.

Consequences, exact given C2': (i) in the inertial range the fixed point is `phi = 1` (LOOPA1: the LRA net flux equals
`eps` at `K_o = 1.72`), so the far range is that of LOOPA2; (ii) the problem becomes nonlinear in the energy, but in the
scaled wavenumber `kappa` the self-similar state is still stationary, with `phi(kappa)` one more unknown function;
(iii) the loss rate of a mode becomes `eta(kappa) kappa^(2/3)` with `eta(kappa) = sum over catalyst sizes of phi(s kappa)`
times the LOOPA2 rates; it can in principle become zero or negative where only middle-leg catalysts remain.

Direction of the effect, stated before running: **not determined on paper.** Two effects compete. Removing the
fictitious large catalysts weakens the exchange that spreads energy to ever larger sizes (it is mostly
backscatter and sideways diffusion: 30% of events land at larger size), which should narrow the spectrum and lower
`S q^2/eps`; but it also weakens the net forward exchange at the energy peak (`phi` 0.62 there), which should raise it.

## Numerics (frozen)

- Library `la_shear_sc.py`: identical to `la_shear.py` except that the kernel is split into catalyst-size groups of
  one bin width in `ln s` (group 0 is the lump of catalysts below `chi`, averaged over `s < chi` with the weight
  `s^(4/3)` that the lump's second-moment rule uses), each group multiplied by `phi` at its centre for each parent bin,
  and the loss rate interpolated in `ln kappa` along each path.
- Scored grid: as LOOPA2 base (16 x 32 directions, bin 0.1725, `dt` 0.02, `chi` 0.25).
- Fixed point: start from `phi` of the committed LOOPA2 base spectrum; each iteration solves the self-similar state
  (growth rate by stationarity, flux normalised to `eps`) and sets `phi <- (phi + phi_new)/2`. Converged when
  `max |phi_new - phi| < 0.01` over all bins; at most 12 iterations, else **FAIL** (no self-consistent state found).

## Criterion (all must hold for PASS; targets and limits identical to LOOPA2)

- Self-checks: (T3) with `phi = 1` everywhere the new library reproduces the LOOPA2 base `P/eps` (2.473) and growth
  rate (0.1487) within 0.5%; group kernels conserve the trace to 1e-6; `eta > 0` in every bin with `phi > 0.01`;
  identity `lam = 2(-uv/q^2) - 2 eps/(S q^2)` within 2%; compensated spectrum over `50 < kappa < 300` equal to `K_o`
  within 5%; energy arriving below the bottom bin under 0.1%; dominant eigenvalue real.
- Convergence, each changing `P/eps` by less than 2%, each started from the converged `phi` of the scored grid and
  iterated to the same tolerance: (a) half bin width; (b) 24 x 48 directions with `dt` 0.01. A check that cannot be
  run in the session counts as failed.
- `P/eps` in [1.3, 1.9]; each of `uu, vv, ww, -uv` over `q^2` within 20% of 0.552, 0.160, 0.280, 0.156.

Reported, not scored: `S q^2/eps` (seen targets about 9.2 and 11.4); the energy peak; `phi` at the peak; the LOOPA3
length-scale ratios of the converged state by the LOOPA3 model-side procedure (their data have been seen, so they
are not a test). The outcome goes in `NOTES_A.md` with the assumption that broke.
