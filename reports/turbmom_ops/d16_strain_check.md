# D16 follow-up: streamwise strain screen

**Reservation:** Codex, queue item 1, base `5f27208`, branch
`codex/turbmom-d16-strain-check`. Scope: this note and a data-only validation
script and log. Claude owns the D17 derivation and main integration.

## Test fixed before evaluation

Test whether `|u'v'|/k` at the Reynolds shear-stress maximum falls monotonically
with the signed normal-production share `(u² − v²) U_x / (−uv U_y)`. Report
the rank correlation and order reversals on eligible rows, and flag ties at
zero streamwise strain. Repeat with the ratio of the integrated production
terms on the common measured profile support, including the radial weighting
for the round jet. Pointwise values use the same transverse location.

Use the reported profile and spatial similarity scaling to differentiate the
mean flow at fixed transverse position. A time-evolving parallel DNS has
`U_x = 0`. Keep the round jet's hoop contribution separate from the requested
proxy. A spatial mixing layer needs both its thickness growth and centreline
drift. Missing stress components or growth/trajectory data make a row
ineligible for the rank correlation. List such rows and still report any
directly available stress/energy ratios. Record measurement method and supplied
reading bounds. Refining the interpolation grid checks the calculation only.

A resolved order reversal fails the proposed monotonic relation. The
paper-side prediction in D17a is that the monotonic fall fails. This tests a
data diagnostic and does not calibrate a solver.
