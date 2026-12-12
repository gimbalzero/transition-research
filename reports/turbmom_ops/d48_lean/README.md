# D48. Conditional strict ordering of jet spreading rates

The Lean 4.19.0 theorem `D48.round_faster` proves that the round jet spreads
strictly faster than the plane jet for any common member of C_f admitting
the stated similarity solutions. See [D48 §§4–5](../../turbmom_derivations.md)
at 431f1a4. This excludes the committed ratio band ending at one, with no
uniform error margin. It says nothing about §10's wake uniqueness claim.

## What enters the proof

* `Scalar` lists the elementary order and arithmetic facts used of real
  numbers. The result is polymorphic in that interface. This Std-only file
  does not construct the reals or instantiate the interface with mathlib.
* `Cf` specifies one jointly continuous stress function T(f,p) on
  [h,1] × [0,∞), zero at zero slope, strictly increasing and unbounded
  in p. Here h+h=1. Only strict increase is needed once profiles exist.
* `Profile` assumes the inverse coordinate reduction from §5(i).
  q=1−f, X gives position, p is the positive magnitude of the direct
  profile slope, R is stress divided by f. Both axes have X=R=0.
  Both profiles reach X=1 at h. The stress identity and inverse slope
  are explicit. `Left` defines the left derivative by upper and lower
  secant tests. No finite axis derivative is required.
* `Similarity.plane` and `.round` assume §5(ii) after clearing factors
  of two, using X′=1/p. `.rangeF` records the positive profile range.
  `.discAverage` is E3, the strict excess of the round disc average
  over the local value for a decreasing profile. The averaging integral,
  chain rule and reduction from the thin-layer PDE remain outside Lean.
* `.compactR` and `.compactX` require attainment of the maximum of
  R_round−R_plane and X_plane−X_round on each closed initial interval.
  This is the only input from continuity and compactness. It does not
  prescribe the sign or location of either maximum.

## Checked argument

If a difference starts at zero and is nonnegative at a positive t,
it achieves a maximum somewhere positive on [0,t]. Even if the maximum
occurs at zero, t itself then ties it. At that positive maximizer,
strictly ordered left derivatives in the decreasing direction would give
an earlier larger difference by the secant definition. Lean proves this
comparison lemma. Under S_round ≤ S_plane, the ODEs and the shared
stress function first force R_round < R_plane. Inverting the slopes
then forces X_plane < X_round, contradicting the common half-width.
No uniqueness at the singular axis, fitting or sampled solution enters.

## Replay

Run `python tools/verify_logs.py validation/turbmom_d48_lean.py`.
The checker runs Lean at trust level zero with warnings fatal, checks the
axiom report and prints the source digest. With no matching Lean on PATH
it downloads and verifies the pinned Linux x86-64 archive using curl,
tar and zstd. Keep the log in the same commit as any proof edit so
changed-log CI replays it. The absence of global axioms does not discharge
the hypotheses above. In a negative control, weakening the strict disc
inequality to a weak one failed type checking at the strict product step.
