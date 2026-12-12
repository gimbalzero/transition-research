# What an external spectrum contributes to a three-wave correlation

## Test fixed before the calculation

Use the triad, triple T, phases and viscosity of Coupled.md. Keep the
triad amplitudes equal to one. Replace the fourth mode by any finite
collection n(1,−1,0) with the same polarization (2,2,−1), n distinct
positive integers. Predict that the initial cubic coefficient is 440 plus
a sum of single-mode contributions proportional to each squared amplitude.
Test a joint case n=1,2,3 against the uncompressed convolution. Check the
rational dependence on n, including whether the large-n limit is finite.
The n=1 contribution −222 is already known. No measured input.

Generalization to test: single-mode additivity survives for arbitrary
external vectors outside the triad plane if no two signed external vectors
sum to any signed target. Seek a failure when this restriction is removed.

## Second prediction after the ray calculation

The symbol calculation gave a positive suppression weight, 222 at n=1,
increasing to 418, and the joint coefficient −17325652/41405 for n=1,2,3.
For the extra vectors S and (0,2,0) with polarizations D and (1,0,1)
the joint coefficient was 16771/75 versus additive 5882/25.
This suggests an exact alternative for unrestricted finite spectra.

Pair the six leaves of a surviving cubic term by opposite wavevectors.
Each pair is an edge between two of the three measured factors (allow
loops). No proper subset of p,q,−r sums to zero, so the graph must be
connected. Two tree edges then have forced momenta once the last edge
is chosen. Predict that for N initial wavevector pairs the exact cubic
coefficient needs only O(N) fixed-size calculations, even when many
external pairs resonate. Test against direct convolution, including
a dense set of all nonzero vectors in the unit lattice cube modulo sign.

## Finite-time test before evaluating the heat integrals

The graph sum matched the cubic term in all four initial checks, including
the dense unit cube. For a fourth mode of amplitude m at n=1, the next
coefficient divided by ν is −4320 + (6913/3)m², from the time recursion.
It is positive at m²=220/111 where the cubic term vanishes. This suggests
a sign change as time passes for m just above threshold.

Set ν=1 in diffusion units and multiply every input by the same ε. Test
m=1.41 and 1.5 at t=0.001, 0.1, 0.5, 1 and 2 using the full six-leaf
heat integrals. Seek strict sign reversal with a remainder bound and
compare the same inputs with the original-modes-only calculation.
