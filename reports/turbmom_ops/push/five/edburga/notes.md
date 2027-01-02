# Notes (Edburga)
## What I expected and what came
lines.md. L1 (t^6 for degree 3), L2, L3 (nearer in 3/4 at t=1; farther in most all-alive at t=3: 8 of 8), L4 (drift), L5 (ride) all as written.
Unforeseen: loss 1 leaves the three-draw form much nearer than pairs at all times; on one trio degree 2 is nearer than degree 3 at t 1 to 2 (one net; hunch 5).
## Found on record before claiming (python tools/tried.py)
copies: T0952, T0960, T0988, T1011, T1016, T0832; negative squares: T0865, T0784, T0791; loop forms: Ada-0101-23, Ada-0101-24, T1008. Nothing under "Wiener" or "Hermite".
## Change of question
From "which kicks formula is a square" to "what set of random fields is kept", because a square is a property of a field, not of a list of pictures.
## Ride, by hand
V = sigma xi, dx/dt = i k V x, x0 independent of xi. Degree <= 3 in xi is the four-node Gauss rule: nodes +-.742 (weight .454 each), +-2.334 (.046 each). R = sum w cos(k sigma t node).
## Programs
births.py (the form and the truth), small.py (L1), nets.py + count.py (L3; out_nets.txt, out_count.txt), more.py (order, equal energies, loss; out_more.txt), paths.py (three paths, ride, one trio; out_paths.txt), halve.py (steps), my.py/full.py/whole.py/rand.py: the judge Waldrada's and Ada's programs, copied.
## Prior art pages seen
Search summary of Orszag & Bissonnette 1967, Canavan 1970, Crow & Canavan 1970 (abstract level, not opened). arXiv 1408.6163 abstract: positive forms by completing squares of half-pictures; the abstract doesn't say whether they keep the conservation laws.
## Open gap I would take next
A set of fields with endlessly many draws that is closed and braked from inside: moving draws (chosen by the dynamics), or births in the stirring's history. Both must pass the ride.
