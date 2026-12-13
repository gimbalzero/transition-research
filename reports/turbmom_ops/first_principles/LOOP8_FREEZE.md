# Scrambling with memory: the new eddy inherits from its parents (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp12_handover_memory.py` exists.
Not blind to the straight-shear medians (seen since LOOP2).

## Derivation

Every version so far re-injected scrambled energy as an isotropic eddy: the new eddy remembered nothing. The
equations say otherwise. The nonlinear term that creates the amplitude of mode `k` is the sum over pairs
`p + q = k` of `-i (k . u(p)) u(q)`, projected perpendicular to `k`:

1. The new amplitude is a projected copy of the velocity of a parent eddy, `u(q)`. Its covariance is therefore
   the parents' stress tensor seen in the plane perpendicular to `k`: `P(n) R P(n)`, with `n = k/|k|` and
   `P = 1 - n n`. It is not isotropic, and it carries the parents' correlation between `u` and `v`.
2. The amount created at direction `n` is weighted by the coupling `(k . u(p))^2`, i.e. by `n . R . n`.
   So births are not uniform in direction: density proportional to `(n . R . n) trace(P R P)`.
3. The same coupling removes energy from a mode (LOOP4): rate `3 s S (n . R . n)/q^2`.

Nothing here is a constant. Energy is conserved by normalising the births to the energy removed. The covariance
`P R P` is positive, so the model stays realisable.

## Model

Exact Kelvin modes in uniform shear, inviscid. A mode at direction `n` dies at the rate of item 3; energy is
re-created with the direction density of item 2 and the covariance of item 1 (normalised to unit trace), all with
the model's own `R`. Solved as a fixed point on `R/q^2` (under-relaxation 0.5, tolerance 1e-6, at most 400
iterations) with the renewal equations, total shear up to 60.

## Assumptions (not derived)

M1. The parents' statistics are represented by the one-point tensor `R` (all scales lumped together; no
    dependence on the triad geometry beyond the projection and the coupling).
M2. The time scale follows `1/S` (as LOOP4); the one number `s` is chosen by maximum growth on the grid 0.1 to 1
    in steps of 0.1 and 1.25 to 3 in steps of 0.25. LOOP6 showed that this selection rule fails when the linear
    operator is itself unstable; it has not failed on straight shear. The table against `s` is printed so that the
    form (M1) can be judged separately from the selection (M2).
Known weakness (as LOOP4): the coupling includes pure sweeping.

## Frozen predictions and criterion

Four ratios against the Rogers & Moin medians (`St >= 8`), 25% each, `s*` interior, fixed point converged, ratios
at `s*` changing by less than 1% when directions per angle and steps are multiplied by 1.5. Stated purpose: the
shear stress has been low in every version (LOOP4: 0.127 against 0.156, -19%). If memory is the missing piece,
`-uv/q^2` at `s*` must be closer to 0.156 than LOOP4's 0.127; if it is not, the derivation above does not explain
the shortfall, whatever the verdict on the 25% criterion.
