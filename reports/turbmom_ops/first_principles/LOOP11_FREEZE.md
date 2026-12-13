# Why maximum growth worked, and what replaces it on curved flow: frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp15_curved_transient.py`
exists. NOT BLIND: all rows of the curved-flow data were seen in LOOP6.

## Derivation

1. The parameter-free theory (LOOP9) gives a scrambling rate that rises with wavenumber, `eps^(1/3) k^(2/3)` times
   a pure number. So in a shear `S` the lumped parameter `s = sigma/S` is not one number: every eddy size has its
   own `s(k)`, small for large eddies and large for small ones.
2. In the lumped models the growth rate `lambda(s)` of straight shear has an interior maximum (LOOP2: `s` = 0.32,
   LOOP4: `s` = 0.45). With all sizes present, each size band grows at its own `lambda(s(k))`, so after a long
   time the band at the maximum dominates the energy. "Maximum growth" is therefore not a principle; it is the
   long-time outcome of straight shear, where every size has had time to compete.
3. With destabilising curvature `lambda(s)` rises monotonically as `s` falls (LOOP6 table): the largest eddies
   would win, but only after a time that the experiments (total strain 4 to 10) do not have. Over a short distance
   the eddies present are the ones that entered: those selected in the straight section, with their `s`.
4. Hence for the curved section: an initial-value problem. Start from the long-time straight state, switch on the
   curvature at total strain zero, keep `s` at its straight-shear value, and follow the stresses in time.

## Model and method

Uniform-rate form (LOOP2, `s` = 0.32) and coupling form (LOOP4, rate `3 s (n.R.n)/q^2`, `s` = 0.45), both with
isotropic re-injection and the exact curved-flow operator of LOOP6, inviscid. Solved as a population of modes
(directions from a Gauss-Legendre by uniform grid, a new batch born every step with the energy removed in that
step, weights pruned below 1e-6 of the newest). Spin-up under straight shear for total shear 40, then curvature
for the measured `|tau| (1 - Sc)` of each case, `Sc` from the last station. Nothing is fitted.

Self-checks frozen in advance: after spin-up the uniform form gives (0.520, 0.156, 0.324, 0.114) and the coupling
form (0.511, 0.182, 0.306, 0.127), each within 2%; halving the time step and doubling the directions changes the
final ratios of case D by less than 2%.

## Frozen criterion

Scored form: the coupling form (the one that passed LOOP10). At the mean of the last two stations, per case, as
LOOP6: three normal-stress fractions and `|uv|/q2` within 25% (or 0.02 absolute where the measured value is below
0.05). PASS only if at least 5 of 6 cases pass and the self-checks hold. The uniform form and the full
trajectories are printed, not scored.
Limits stated in advance: not blind; the inlet state is the model's own straight state, not the measured one;
keeping `s` fixed ignores any change of the eddy sizes within the curved section.
