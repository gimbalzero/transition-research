# Line A (size transfer) notes: frozen tests and verdicts

Sandbox line A, 2026-12-13. Screen-grade throughout: nothing here is a law, a result, scoreboard evidence or README
material. Each test was frozen (`LOOPA<n>_FREEZE.md`) and pushed before it was run. Python: the pinned venv.

## LOOPA1: isotropic checks of the triad pair-exchange kernel. PASS

Frozen 453e004, run 88b9e61, log `fpA1_isotropic_checks.log`. Isotropic theory only; no shear number.
- S1 isotropic reduction of the LRA energy equation: worst relative error 9e-15 (limit 1e-10).
- S2 EDQNM integrator test: net flux 1.008 eps (limit 3%).
- S3 the response-kernel factor: `c = 1` gives `K_o = 1.367`, `c = 2` gives 1.7223; exactly one within 2% of 1.72.
  This settles the factor of two left open in LOOP9.
- S4 response function against the paper's figure: within 0.002 at four points. S5 grids doubled: change 1e-6.
- Reported: gross upward flux 2.24 eps, downward 1.24 eps; 30% of events land at larger size; 83% within 45 degrees
  of the parent direction. So LOOP13's "forward by a factor two, direction forgotten" is not what the closure says.

## LOOPA2: homogeneous shear with the triad hand-over (Kolmogorov catalyst, C2). FAIL

Frozen 963ed34; base run 41491f5; convergence runs in this session (see below); score in `fpA2_score.log`.
Not blind (all targets seen before).

| Quantity | Model | Target | Error | Limit |
|---|---|---|---|---|
| P/eps | 2.473 | [1.3, 1.9] | outside | FAIL |
| uu/q2 | 0.483 | 0.552 | -12% | pass |
| vv/q2 | 0.209 | 0.160 | +31% | FAIL |
| ww/q2 | 0.308 | 0.280 | +10% | pass |
| -uv/q2 | 0.127 | 0.156 | -19% | pass |

Growth rate 0.1487, `S q2/eps` 19.5. Self-checks: kernel trace 1e-8, identity 2.04e-2 against 2e-2 (**fail**, by a hair),
compensated spectrum 1.822 against 1.72 (+5.9%, **outside the frozen 5%**: a second failed self-check that the earlier
session had not recorded), energy below the bottom bin 2e-6, eigenvalue real.
Convergence (run in the resumed session, exactly as frozen):
- (a) half bin width: `P/eps` 2.379 against 2.473 (**-3.8%, outside 2%: FAIL**); growth 0.1442; the stress fractions
  move by at most 0.002. So `P/eps` is not converged at the scored bin width; the verdict on `P/eps` (outside
  [1.3, 1.9]) cannot be rescued by refinement (2.38 is still far outside), the `vv` miss is unaffected.
- (b) 24 x 48 directions, half step: started, stopped unfinished at the session end (bracket found, no root). FAIL
  as frozen ("a check that cannot be run counts as failed").
- (c) `chi` 0.125 on the grid of (b): not run. FAIL as frozen.
Score log `fpA2_score.log`: VERDICT FAIL.

Assumption that broke: C2, the catalyst taken as the Kolmogorov spectrum at every size. Reasoning in
`LOOPA4_FREEZE.md`: the model's own spectrum is 0.62 of Kolmogorov at its energy peak and 0.04 to 0.35 at the larger
sizes that hold 44% of its energy, so the large eddies are exchanged by catalysts that are not there. This is a
reading from the committed state, tested in LOOPA4. Note (reading, not a change of verdict): `vv/q2` 0.209 fails
against the low-Reynolds-number DNS but lies between the wind-tunnel values 0.188 and 0.223.

## LOOPA3: blind length-scale and growth predictions against AGARD HOM21/HOM22. FAIL, 0 of 7

Frozen 579a349 (amendment 1 at 687f452 before any data was opened); prediction table d335850 committed before the
data; scored at 41491f5, log `fpA3_compare.log`.

| | Quantity | Predicted | Measured | Error |
|---|---|---|---|---|
| A1 | L11,1 eps/u1'^3 | 0.796 | 0.550 | +45% |
| A2 | L11,2/L11,1 | 0.478 | 0.341 | +40% |
| A3 | L11,3/L11,1 | 0.180 | 0.245 | -27% |
| A4 | L22,1/L11,1 | 0.165 | 0.225 | -26% |
| A5 | L33,1/L11,1 | 0.208 (declared not predicted) | 0.337 | -38% |
| B1 | d ln q2/d(St) | 0.149 | 0.044 | +237% |
| B2 | d ln L11,1/d(St) | 0.074 | -0.034 | -318% |

Limits: B1 and B2 rest on 2 or 3 points per file in HOM22, one file with a negative energy slope; the frozen data
procedure is weak there, and the miss says as much about the procedure as about the model. A1 shares the energy
balance that fails in LOOPA2, as stated in advance. A3 and A4 miss by 1-2 points beyond the limit. The DNS (HOM23,
not scored) gives `L11,2/L11,1` 0.41 to 0.48 against the model's 0.48.
Convergence: not done. The script `fpA3b_convergence.py` (LOOPA3 quantities on the half-bin-width state) is
written but was not run before the session ended. The LOOPA3 numbers therefore lack the two-resolution check; given
that LOOPA2's `P/eps` moves 3.8% under the same refinement, A1 and B1 are expected to move by a few per cent, which
cannot change 0 of 7 except possibly A3/A4 (1-2 points beyond 25%).

Assumption that broke: the same as LOOPA2 (the model's large eddies are too big for its dissipation: `S L11,1/u1'`
7.5 against 3.9). The shape ratios A2 to A4 say in addition that the model's large eddies are more elongated in `x`
than the measured ones.

## LOOPA4: the catalyst is the flow's own spectrum (C2 replaced by C2'). NOT COMPLETED; FAIL as frozen

Frozen dbd9bd2 (C2 named as the broken assumption, on paper, from the committed LOOPA2 spectrum). A smoke run of the
library on a 4 x 8 grid (crash test only, not scored, numbers not used) was made before the freeze was pushed.
- T3 (with `phi = 1` the new solver reproduces LOOPA2): `P/eps` 2.462 against 2.473, growth 0.1481 against 0.1487,
  both within 0.5%: PASS (log `fpA4_t3.log`).
- Fixed point (log `fpA4_base.log`), stopped after 2 of at most 12 iterations at the session end:

| Iteration | max change of phi | growth | P/eps | S q2/eps | uu | vv | ww | -uv |
|---|---|---|---|---|---|---|---|---|
| LOOPA2 (phi = 1) | | 0.149 | 2.47 | 19.5 | 0.483 | 0.209 | 0.308 | 0.127 |
| 1 | 0.119 | 0.105 | 1.87 | 16.3 | 0.495 | 0.194 | 0.311 | 0.115 |
| 2 | 0.075 | 0.099 | 1.80 | 15.9 | 0.491 | 0.196 | 0.313 | 0.113 |

  Not converged (tolerance 0.01), so as frozen there is **no verdict but FAIL**; convergence runs (a), (b) not run.
- What the unconverged iterates show (reading, not a result): making the catalyst self-consistent moves `P/eps` into
  the frozen band (1.80) and lowers `S q2/eps` (15.9, still well above the seen 9 to 11), but **lowers the shear
  stress** (0.113, -28%, outside 20%) and leaves `vv` at +22%. If the trend held, the state would fail on `-uv`
  and `vv` instead of `P/eps`. The identity self-check was at 2.4% (outside 2%) at iteration 2.
- Assumption that broke, as far as can be said: C2 was inconsistent and correcting it fixes the energy balance in
  the right direction, but the remaining excess of large-eddy energy and the falling shear stress point at what C2'
  still keeps: C2'a (isotropic catalysts: the energy-containing eddies' anisotropy does not act) and C2'b (the
  inertial-range response time used at the energy-containing sizes). Not separated by this test.
