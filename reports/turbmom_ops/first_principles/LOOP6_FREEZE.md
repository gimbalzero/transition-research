# Blind test of the uniform hand-over on curved shear flow: frozen before any data row is read (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp9_curved_predict.py` and
`fp10_curved_compare.py` exist and before the data rows are opened.

## What has and has not been seen

Target: Holloway & Tavoularis (1992), uniformly sheared turbulence on curved streamlines, AGARD AR-345 case HOM27,
files A to F (three stabilised, three destabilised; G to L are length scales and are not used). Seen so far: the
directory listing and the label and column-name lines of each file (case type, radius `Rc`, shear `A = dU/dn`,
columns `S, s/h, tau, U, u^2/q^2, v^2/q^2, w^2/q^2, uv/q^2, uw/q^2, q^2`). No data row has been printed or read.
From general knowledge: stabilising curvature is known to reduce the shear stress; no numbers are remembered.

## Model: LOOP2/LOOP5 unchanged, with the exact operator for curved streamlines

For streamlines of radius `r` with speed `U(r)`, in the frame that turns with the streamline the mean flow is a
plane shear `S_eff = dU/dn - U/r` with frame rotation `Omega = -U/r` about the axis that makes (streamwise, outward
normal, spanwise) right-handed. With the curvature parameter `Sc = (U/Rc)/(dU/dn)` (first column of the data),
`omega = Omega/S_eff = -Sc/(1 - Sc)`. Every Fourier mode follows, exactly,

    du_i/d beta = -A_ij u_j + 2 k_i k_m A_mj u_j / k^2 - 2 (delta_im - k_i k_m/k^2) (omega z x u)_m ,

with `A` the unit shear and `dky/d beta = -kx`. N is the uniform isotropic replacement at rate `s`, and
`s* = argmax lambda(s)` on the grid of LOOP2 (0.1 to 1 in steps of 0.02, 1.25 to 6 in steps of 0.25), allowing
decay (`lambda > -s`). Viscosity: `d = 0` (the experiments give no dissipation; they are at higher Reynolds number
than the DNS of LOOP5). A second table at `d = 0.0293` (LOOP5's value) is printed as a sensitivity, not scored.
A negative shear `A` is the mirror image of a positive one: the ratios are the same and `uv` changes sign.

Self-checks frozen in advance: (i) at `omega = 0` the table reproduces LOOP2 (`s* = 0.32`, ratios 0.520, 0.156,
0.324, 0.114); (ii) a single mode with `k` along the span grows as `exp(sqrt(2 omega (1 - 2 omega)) beta)` at
`omega = 0.25`, i.e. rate 0.5, to 1e-3 (the Bradshaw-Richardson criterion: unstable for `0 < omega < 1/2`).

## Order of work

1. `fp9_curved_predict.py` writes the predicted ratios on the grid `Sc` = -0.30 to 0.30 in steps of 0.02
   (`fp9_curved_table.json`). It is committed and pushed before step 2.
2. The six files are then copied into `data/` unchanged, and `fp10_curved_compare.py` takes, for each case, the
   mean of the last two stations (ratios and `Sc`), interpolates the table linearly in `Sc`, and scores.

## Frozen criterion

A case passes if `uu/q2`, `vv/q2`, `ww/q2` are each within 25% of the measurement, `|uv|/q2` is within 25% (or
within 0.02 in absolute terms where the measured value is below 0.05), the sign of `uv` is right, and `s*` is not
at an end of the grid at either neighbouring table point. Overall PASS only if at least 5 of the 6 cases pass and
both self-checks hold. If a measured `Sc` lies outside the table, that case fails.
Known weaknesses stated in advance: the model gives the long-time state, the experiments have finite total strain;
`d = 0` although LOOP2's inviscid shear stress was already 27% low on the straight DNS case, so a uniform
shortfall in `|uv|` is expected and would count as failures.
