# Line A (size transfer): report of the sandbox session

Screen-grade, sandbox only. Nothing here goes into the scoreboard, the README, the ledger or a numbered result.
Details and numbers: `NOTES_A.md`; freezes `LOOPA1_FREEZE.md` to `LOOPA4_FREEZE.md`; logs beside the scripts.

## The question
LOOP13 failed (`P/eps` 1.25, `-uv/q2` 0.095) with a hand-over that moves energy only to smaller sizes, by a fixed
factor, with an isotropic new direction. Line A asked what the triad interactions of a borrowed parameter-free
closure (Kaneda's LRA) actually say the hand-over is, and whether using that in homogeneous shear works.

## What was derived (LOOPA1, isotropic theory only: PASS)
- The closure's energy transfer is a sum of two-body exchanges between two legs of each triangle, with the third leg
  as catalyst. It moves energy both ways (gross up 2.24 eps, down 1.24 eps), mostly in small steps (90% change size
  by less than e^0.5) and mostly keeping direction (83% within 45 degrees). LOOP13's assumption is not what the
  closure says.
- The factor two in the response kernel left open in LOOP9 is settled: only `c = 2` reproduces `K_o = 1.72`.
- With polarisation: the out-of-plane part is passed on as a passive scalar, the in-plane part as a 2D triad (signed).

## Frozen tests and verdicts
- LOOPA1 isotropic self-checks: **PASS** (all five).
- LOOPA2 shear with the triad hand-over and a Kolmogorov catalyst at every size: **FAIL**. `P/eps` 2.47 (band 1.3 to
  1.9), `vv/q2` +31%; `uu` -13%, `ww` +10%, `-uv` -19% pass. Two self-checks fail narrowly (identity 2.04% against
  2%, compensated spectrum +5.9% against 5%). Convergence: half bin width moves `P/eps` by -3.8% (fail); the
  direction and catalyst-cut checks were not completed (count as failed). The verdict is not a resolution artefact:
  the refined `P/eps` is 2.38.
- LOOPA3 blind length scales and growth against AGARD HOM21/HOM22: **FAIL, 0 of 7** within 25%. The large eddies are
  too big (`L eps/u'^3` +45%, `S L/u'` 7.5 against 3.9) and too elongated; growth rates miss badly, but the HOM22
  procedure (2 or 3 points per file) is weak. No two-resolution check was completed for these numbers.
- LOOPA4 self-consistent catalyst: **not completed, FAIL as frozen.** Self-check T3 passes. Two of at most twelve
  fixed-point iterations ran: `P/eps` 2.47 -> 1.87 -> 1.80 (into the band), `S q2/eps` 19.5 -> 15.9, but `-uv/q2`
  0.127 -> 0.113 (-28%) and `vv` +22%. Not converged, no convergence checks.

## The assumption that broke
On paper, from the committed LOOPA2 state: C2, taking the catalyst of every exchange as the inertial-range
spectrum at all sizes. The model's own spectrum is 0.62 of that at its energy peak and 0.04 to 0.35 at the larger
sizes that hold 44% of its energy; the large eddies were being exchanged by catalysts that do not exist. Correcting
it (LOOPA4) moves the energy balance the right way, which supports the diagnosis, but costs shear stress. Not
broken on present evidence: the Markov step (it reproduces `K_o`) and the self-similar ansatz (DNS and experiment
hold `S k/eps` near 5). Direction memory of daughters is not separated from the change of size kernel.

## Limits
- Everything not blind except LOOPA3; one flow (homogeneous shear); infinite Reynolds number against low-Re DNS
  targets (`vv/q2` 0.209 fails against the DNS 0.160 but sits between the wind-tunnel values 0.188 and 0.223).
- Numerical: `P/eps` is converged to about 4% in bin width, not 2%; direction convergence was not reached.
- Prior art (BEFORE report): the pair-exchange reading is known (N1); its use with exact RDT and a fixed catalyst
  in shear may not be (N2, low confidence, shallow search). No AFTER check was done.

## What I would do next
1. Let LOOPA4 finish as frozen (`fpA4_selfconsistent.py base`, then `bins`, `dirs`; about 15 min per iteration on
   4 cores, `dirs` several hours) and score it; it is frozen and must be run as is.
2. Run `fpA3b_convergence.py` and the LOOPA2 `dirs` and `chi` parts so every reported number has its check.
3. If LOOPA4 converges with `-uv` low, the next single statement to test is C2'a: catalysts carrying the
   anisotropic energy of the energy-containing eddies (the closure's quadratic term in full at those sizes). Derive
   the direction of its effect on `-uv` on paper first.
