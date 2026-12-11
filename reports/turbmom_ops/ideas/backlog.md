# Idea backlog

Charters waiting for an audition ([lines.md](../lines.md#scout-and-backlog)). Anyone may add one; say who. Each
entry: the foundation in one paragraph, which hard requirements and known limits ([requirements.md](../requirements.md))
it addresses, which judged negatives it avoids and why, and the one cheap test that would kill it.

Status values: `waiting`, `prior-art checked`, `auditioning`, `admitted as <line>`, `dropped (reason)`.

| # | Idea | Source | Status |
|---|---|---|---|
| I1 | **Marginal stability of the mean flow.** The eddies take whatever momentum keeps the mean profile at the edge of instability; the stress follows from that condition, with no wall distance. | coordinator, 2026-12-11 | admitted as `stability` |
| I2 | **Non-local stress.** The stress at a point is an integral of the mean strain over a neighbourhood whose size is set by the flow itself. | coordinator, 2026-12-11 | admitted as `nonlocal` |
| I3 | **A class statement from D44.** Show that no eddy viscosity of a defined local algebraic class can pass the plane jet, round jet, wake, mixing layer and wall jet rows together. | coordinator, 2026-12-11 | waiting (impossibility result, [goal.md](../goal.md)) |
| I4 | **Wall-grown internal layer after reattachment**, tested below 0.15 step heights. Needs near-wall data in the recovery region, which is not committed. | D43 | waiting (blocked on data) |
| I5 | **The length from the measured width of the vorticity-bearing region**, the same statement in wall layers and free layers (D43 found width scaling "mixed" in the separated shear layer). | D43 | waiting |
| I6 | **Extra-strain sensitivity (Bradshaw).** A local rule whose length or stress responds to the streamwise strain dU/dx relative to the shear dU/dy. Seed from the `nonlocal` lead (2026-12-11, untested, paper only): at the layer centre |dU/dx|/|dU/dy| is about 0.05 in the plane jet, 0.09 in the round jet and tends to 0 in the far wake and the temporal jet; with Bradshaw's roughly tenfold amplification that is the order wake > plane jet > round jet that the bands need. The mixing layer does not fit in that normalisation. It is local, so outside the `nonlocal` charter | seed, not auditioned | seed, not auditioned |

The scout appends below this line.
