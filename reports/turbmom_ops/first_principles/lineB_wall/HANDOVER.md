# Line B (wall) hand-over, 2026-12-13 (after LOOPB8)

Branch `claude/fp-b-wall`, directory `reports/turbmom_ops/first_principles/lineB_wall/`. Everything screen-grade.
Read `REPORT.md` (summary of LOOPB1-B8), then `NOTES_B.md` (all outcomes), then this file. Next test id: LOOPB9.

## State (verdicts as frozen)
- B1 FAIL, B2 FAIL, B3 PASS (edge, one-sided bias), B4 FAIL, B5 FAIL, B6 PASS, B7 FAIL, B8 FAIL.
- B7 (df9fbc4): one damping rate per eddy (home rate) in the Orr-Sommerfeld/Squire operator. FAIL on refinement
  (9%). Diagnostic after the verdict (`fpB7b_convergence.log`): direction count is the cause; converged ratio
  0.486 vs 0.465 measured; slopes 2.4x too large. The rate, not the births, sets most of the ratio (1.07 -> 0.49).
- B8 (df9fbc4): bias of B3 = wall-free state's own error (+6%, same as vs Tavoularis-Corrsin) plus an outer effect.
  Closure Z2 (transported energy is stress-free) FAILS: sub-windows show the ratio falls where `P/eps` does not.
- Replays (verbatim): B1/B2 `REPLAY_REPORT.md`, B3/B4 `REPLAY_REPORT_B3_B4.md`, B3-B6 `REPLAY_REPORT_B3_B6.md`
  (all logs byte-identical; LOOPB5 birth formula independently confirmed on an anisotropic population, 3.8e-4).
  B7, B8 not replayed.
- No Karman constant derived or quoted.

## Left (in order)
1. Replay B7/B8 by one subagent if the coordinator asks.
2. Next frozen test: home-rate model, 28x32 directions, blind slope ratio on sets whose slopes were never computed
   (boundary layers, Couette; B7-c already used pipe 6000/12000, channel 4200, open channel 6000; LM 5200 seen).
3. Derive the eddy family's top (Y3) to fix the slopes; then the LOOP8 projected births as the births rival.
4. Outer drop of `-uv/vv` (pipe/BL lower than Couette): test the eddies of size `delta` on each flow's own profile.

## Pitfalls
- fp2, fp7, fpB3, fpB6 run on import; fpB1, fpB4, fpB5, fpB7 are safe to import.
- fpB7 takes about 10 min on 4 cores; a 28x32 foot about 15 min. Use OMP_NUM_THREADS=1.
- Never edit a FREEZE file. Write only in this directory.
