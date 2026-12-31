# The small flow, for whoever runs it (box 29)
**Read only this page and `nine.py.txt` here.** The prediction is in this folder's `claim.md`; don't open it before your numbers are written down.

Nine numbers a1..a9 follow da_i/dt = nu V_1 delta_i1 - nu V_i a_i + sum_jk Q_ijk a_j a_k, nu = 1/Re (a sheared flow between two free-slip walls, Moehlis, Faisst and Eckhardt 2004; `nine.py.txt` gives Q and V, function `coeffs(Lx, Lz)`; sum Q_ijk a_i a_j a_k = 0). a1 = 1, rest 0 is smooth flow. a1 and a9 are the mean flow.
**Box B:** Lx = 1.75 pi, Lz = 1.2 pi. **Box A:** Lx = 4 pi, Lz = 2 pi. Re = 1e4, 1e5, 1e6 and, if it is cheap, 1e7. Box B first.

**Wanted,** averages over time in the lasting state, each with its error from at least 16 independent runs:
1. <a1> and <a9>.  2. M = <(a1 + a9)/sqrt2>.  3. E = the sum of <a_i^2> for i = 2..8 plus <((a1 + a9)/sqrt2)^2>, over 8; and each of the eight parts by itself.  4. <X^2>/<X>^2 where X is the momentary value of that same mean over the eight (not averaged in time first).

**Mind.** The swirls get slower as Re grows (the time step may grow about as Re^(1/3)); a viscous time is about Re/10. Drop the start until nothing drifts: at least 3 of those times, and check with two very different starts. Two time steps. Exact checks: V_1(1 - <a1>) = -V_9 <a9>, and V_1 <a1> = sum V_i <a_i^2>. Runs that fall back to smooth flow: count and report them.
