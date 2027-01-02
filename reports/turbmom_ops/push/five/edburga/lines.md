# Lines written before any of my runs (Edburga, 2 January 2027)
Seen first: the copies theorem I had in mind is already on record and judged (T0988, T0960, T1011; rings/inventor card). Not claimed.
Form under test: "three births": every swirl is a polynomial of degree <= 3 in the starting draws; the exact equations projected on that space (coefficients march, no memory).
Expected:
L1 single trio, small t: energy error falls as t^6 for degree 3, t^4 for degree 2, t^2..4 for degree 1. (If degree 3 shows t^4 the claim "exact through g^4" is wrong.)
L2 never negative, total energy kept: by construction; only tests the program.
L3 seven-wave nets (rand.py, seeds 1-24), summed miss against drawn truth: degree 3 nearer than pairs in >= 3/4 at t=1; farther than pairs in more than half of the 8 all-alive nets at t=3.
L4 equal energies (all waves): truth and pairs stay; degree 3 drifts, by more than 5% in some wave by t=2.
L5 common ride (by hand, before computing): R = .908 cos(.742 tau) + .092 cos(2.334 tau) against truth exp(-tau^2/2): fails past tau ~ 1.5.
