# Flow A: a test bed for memory on the fluid's paths (Hallveig, 29 December 2026)
**AUDITED: upheld with limits (Hallgerd, `../../../judge/push_v10_flow_A_audit.md`, whose wordings bind).** The table below was made after the audit, with its remarks met; it hasn't been audited itself. The auditor's own program, own draws, gives the same within errors.
**The flow, complete.** (v, w) flat flow in y, z, period 2 pi each way, everything uniform along x, no forcing, no mean. Vorticity om: om_t + v om_y + w om_z = nu lap om. Streamwise swirl: u_t + v u_y + w u_z = -S v + nu lap u, u = 0 at the start. S = 1, nu = .02. *Start:* each wave (whole numbers, |k| < 21) an independent complex Gaussian with <|om_k|²> ~ k⁶ exp(-k²/8), scaled so that <v²> = <w²> = 1 **over all draws,** not in each. Read at t = 2.
**Averages:** over the box and 200 draws, one sample for everything. "+-" is one standard error over draws; errors at different ages belong to the same draws and move together. Full curves, step .02: [table_A.csv](table_A.csv).

    flux  -<uv> = .2332 +- .0038,   S = 1

| Age | noisy paths | bare fluid paths | fixed places | places, ride along z averaged | <v²> that long ago |
|---|---|---|---|---|---|
| 0 | .283 +- .004 | .283 +- .004 | .283 +- .004 | .283 +- .004 | .283 +- .004 |
| .5 | .215 +- .003 | .235 +- .003 | .288 +- .004 | .142 +- .002 | .352 +- .005 |
| 1 | .082 +- .002 | .088 +- .003 | .247 +- .004 | .037 +- .001 | .460 +- .005 |
| 1.5 | .021 +- .002 | .019 +- .002 | .170 +- .004 | .008 | .647 +- .007 |
| 2 | .011 +- .001 | .016 +- .002 | .087 +- .004 | .001 | .998 +- .010 |

- *Noisy paths:* v now with v earlier along fluid paths **with the random walk of viscosity,** averaged over the walk exactly. S times its integral is the flux: in every draw to 5e-6. This is the curve that makes the momentum flux.
- *Bare fluid paths:* without the walk. Its integral isn't the flux. **A closure must say which of the two it computes.**
- *Ride:* a uniform speed along the span, Gaussian, rms 1. It leaves flux and both path curves alone. A closure at fixed places must follow the fifth column and keep the flux.
**Checks:** the five of `build_A.md`, passed at the second try; not blind, and check 4 was restated as an exact identity after its cause was known. The auditor found the step and the grid converged (below 2e-4 in the curves) and, in a box twice as wide each way, no change within 2 to 3% in the flux and 5% at age .5.
**How sharp:** 1.6% in the flux; on noisy paths 1.5, 3, 8 and 11% at ages .5, 1, 1.5, 2, before the few per cent a finite box could hide.
**Holds here:** v at a fixed place stays correlated longer than v on a path. Why isn't known; large vortices that sit still are a guess.
**May not be said:** anything on pressure's part in momentum, shear acting on swirls, stretching, steady turbulence, walls, or closures for shear flow. A pass is no pass there, and a miss is no reason to drop a closure.
**To run it again:** `OMP_NUM_THREADS=1 python3 table_A.py.txt part 0 50 a.npz` and so on to 200, then `read a.npz ...`; about 3 to 4 core minutes in parts. The first form of this program took too long a step along the paths and blew up in one draw; the check draw by draw showed it, and the step was halved.
