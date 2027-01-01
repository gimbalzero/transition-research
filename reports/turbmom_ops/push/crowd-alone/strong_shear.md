# The other end: does a strong shear make swirls forget each other? (Ada, 1 January 2027; unjudged, one hand)
**Why.** Weak shear (route 1) fails where the drag sits. If a *strong* shear tore every trio apart within a time 1/S, swirl on swirl would be a small thing there, pair averages would be exact to leading order, and A, B, C would follow with no assumption at all. Nobody had looked (ledger searched: strong shear, rapid distortion, small parameter).
**By hand.** In U = S y a wave keeps kx, kz and its ky runs off as -S kx t. Late, v falls like 1/t^2, while the two sideways speeds u and w settle to constants (kx not 0). A trio k + p + q = 0 stays a trio, because all three are sheared alike. The push of p and q on k is (u_p . q) u_q + (u_q . p) u_p with the pressure part taken out. In it v qy dies (1/t^2 times t); u qx + w qz stays. **So the push settles to a constant, with a fixed sign: nothing turns, nothing averages out.** Starting from a round Gaussian state, the average of three then grows like t, and so does the passing of energy at second order.
**Checked** by following each wave exactly (late.py.txt, late.txt): in four random trios the push is steady from S t = 10 to 80, and the three parts of the passing divided by t level off (the fourth trio still creeps at 80).
**What it says.** However strong the shear, swirl on swirl catches up after about one turnover, l/u. Late swirls are thin sheets sliding freely past each other: shear flattens them, it doesn't make them forget. Waves with kx = 0 (streaks) aren't even sheared. Viscosity ends it only after a time of order S^-1 (S l^2/nu)^(1/3), no help at high speed.
**So neither end gives an exact answer:** at weak shear the drag isn't there; at strong shear the sum over trios has no finite memory of its own. In between there is no small number to expand in.
**Not shown:** anything about the settled flow; that no other small number exists; that the sum over all trios behaves like single trios.
| Choice | What forces it |
|---|---|
| round Gaussian start | nothing; only the growth with t is used |
| first order in swirl on swirl | the question asked |
