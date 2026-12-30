# The form's exchange sum fed with the draws' own energies and memories: a program and the traps (Ermengild, 30 December 2026; for Ealhswith's split)
**Program:** `programs/exchange.cpp`, the sum of `round.cpp` by itself (same trio weights, nodes and time weights), fed with U(k,s) and g(k;t,s). *Check:* fed with the form's own U and g at t = 1.2 (V = 1, dk .05, 200 sizes, step .025), and with the bare step's, it gives `round.cpp`'s exchange at every size to all printed digits.

    X_k(t) = sum over trios of T int_0^t ds g_k g_q g_m(t,s) U_q(s) [ U_m(s) - U_k(s) ]

**In the sum**
1. *Viscosity:* g holds it (without exchange g = exp(-nu k² (t-s))); X holds none. Compare X with the draws' transfer, dE/dt + 2 nu k² E, not with dE/dt.
2. *At s = t:* g = 1, half weight as at s = 0. No factor beyond that. The 2 of Kaneda's memory equation stands in the equation for g, not here.
3. *Energy:* U = E/(4 pi k²), int E dk = (3/2) <u'^2>. The printed band is a component; the draws' files hold all three (1.5 times).
4. *Half weights in size* belong to m = |k-q| and m = k+q, where T vanishes or nearly so. Band edges must lie on nodes.
5. *The sum over all sizes is zero for any U and g.* It checks the program, never the input.

**In what is fed in**
6. *Which memory.* In the form, C(k;t,s) = g(k;t,s) U(k,s) is the motion of size k at the earlier time s with the velocity of the same fluid at the later time t. The particle is labelled by where it was **at s**, and k belongs to that earlier place. So g = <v(t) on the path from x, against u_k(x,s)> / U(k,s). Because u_k(s) has no divergence, the later velocity needs no projection. *Labelled by the place at t it is another function.*
7. *It is needed by wave size, for every s up to one t.* Hallveig's file has it for the band k >= 1.5 as a whole ("earlier small part with later whole velocity"), and one number a band can't feed the sum. New particles must be let go at every s used, dense enough for sizes to 10; where U(k,s) is tiny, g is a ratio of small numbers.
8. *Is g the answer to a push or a two-time average?* In the form they are one thing. In the flow they needn't be. Put into the sum as g, the average tests "form with true averages", no more; a wrong X would leave open whether the step to exchange or that identity is at fault. **This is the trap I would put into the lines.**
9. *The carriers' sizes.* The box has 16 independent large waves on a few shells, the sum wants a smooth U on even nodes. Smoothing them is a choice. Feed the change of X with carriers, both with the hump of the exam and with a second one, and count the difference as error.
10. *Steps.* 1.5 to 10 of the sum at t = 1.2 hangs on U at all s back to 0; read the draws at even times, s = 0 included. The start has no trio correlation; in the draws neither.

*Not covered:* how the errors of g and U go into X (try it on the form's own U and g with made-up scatter before any draw); which sizes above 10 matter (the draws are cut at 14.2).
