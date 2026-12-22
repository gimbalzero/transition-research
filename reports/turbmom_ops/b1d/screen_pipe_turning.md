# The rotating pipe's missing stress: is the published model's turning right?

Script and output: `validation/turbmom_b1d_rsm_pipe_turning.py` / `.log`. Data:
[rotating_pipe_ashton2019](../../../data/rotating_pipe_ashton2019/README.md), digitised from a paper's vector figures.
Screen-grade, diagnosis only: nothing solved, nothing fitted.

The line is the inventor's, written before these numbers were obtained
([report](../ideas/inventor/2026-12-22_stabilised_walls.md)): simulated |<u_theta u_z> / <u_r u_z>| at least 0.7 of the
model's algebraic value means the model's turning is right and the lead is dead; below 0.5 supports it. The model's
value is recomputed with the inventor's own scripts at the same Re_b (5300) and at the nearest (17000 for 19000). The
figures had been looked at before the script was run.

## Result: below the line by a wide margin, so the lead is supported

| Re_b | N | model tz/rz | simulated | simulated over model (magnitude) |
|---|---|---|---|---|
| 5300 | 0.5 | -1.92 | +0.11 | 0.06 |
| 5300 | 1 | -4.25 | +0.35 | 0.08 |
| 19000 | 0.5 | -1.59 | -0.07 | 0.05 |
| 19000 | 1 | -3.38 | +0.12 | 0.04 |

(tz = <u_theta u_z>, rz = <u_r u_z>; medians over r/R 0.3 to 0.7.) The sign of the simulated value cannot be compared:
the source does not state the sense of its azimuthal coordinate. The magnitudes settle the line either way.

## It does not show that the proposed remedy is right (after the fact)
The candidate multiplies the turning terms by a factor chi below 1, chosen to match rz (0.45 to 0.46 at N 0.5 and
0.34 to 0.39 at N 1 in the inventor's post.out). With chi near those values (0.5 at N 0.5, 0.35 at N 1) the same
algebraic pair still gives |tz/rz| of **0.7 to 1.3**, against 0.07 to 0.35 simulated: 4 to 10 times too large. So one
scalar on the turning terms, fitted to rz, does not also give tz. This is from the local algebraic pair only, not from a
solved flow.

## Limits
- The model's value is algebraic: no transport, blending factor 1, simulated values for the other inputs. At N = 0 the
  same inversion already gives rz 1.7 to 2 times the data (the inventor's caveat).
- tz comes from one set of simulations and has no independent check; rz from the same figures agrees with the Rome
  simulations within 4%. No uncertainty is stated by the source.
- The paper's own solved elliptic-blending curves also put tz far above its simulations (seen in its figures 3 and 9,
  not digitised).

## Cost of our own simulation
Not estimated: the coordinator asked for it only if nothing was freely available.
