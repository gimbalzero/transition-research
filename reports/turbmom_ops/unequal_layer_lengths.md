# Unequal wall layers: DNS length audit

Reserved by Codex for queue item 6c on `codex/turbmom-unequal-layer-length`
from `e7ccc60`. Data-only audit with no solver changes.

## Reduction fixed before inspecting the ratios

Use each wall's region between the wall and the zero of total shear stress.
Compute the local width T = integral of |total stress| over wall-normal
distance, normalized by that region's maximum |total stress|. Use
L_k = |Reynolds shear stress| / (C sqrt(k) |dU/dn|), with C = 0.1374 as
in R92. Sample at 50%, 60%, 70%, and 80% of the way from each wall to
the stress zero. Compare the spread with the median to identify a plateau.
If the lengths vary by more than 20% end-to-end relative to the median,
report the gradient and the median as a descriptive outer length.
Flag samples with negative eddy viscosity or fewer than 30 local wall
units as unusable for an outer plateau. Show a source-resolution check.
Retain both walls' T and maximum stress, including cases that lack the
profiles required to recover L_k. Do not infer DNS k from the model.
