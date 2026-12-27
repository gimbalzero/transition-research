EXAMINER REPORT  mode=LINE  commit=fd0566572d892caceb8c4448eac5f0695a5251ae
# Lines: what stays wrong in a pair closure when partners are infinitely many (Ludgera)
**Seen before these lines:** the earlier test's page, programs and logs (its errors 10% to 2%). My program checks (`chk1..4.log`) and one pilot, smallest box only (L = 1, seed 99, `pilot.log`, `chk3.log`): there the hand-down
of the pair closure is off by 0.7% (scrambled 0.7%) at share .5 and by 0 to 2% at .7 and .85. No ring integral, no larger box and no given-energy number has been computed.

## 1. On paper
Swirl a: dx_a/dt = -n_a x_a + c sum A_a x_b x_c + noise, energy E, memory exp(-m t). T_pair(abc) = c (A_a E_b E_c + A_b E_a E_c + A_c E_a E_b)/(m_a+m_b+m_c). Rings: outer trio (abc), inner trios (axy), (bxz), (cyz):

    T_ring(abc) = c^3 [ A1_a Q(xy|bc) + A2_b Q(xz|ac) + A3_c Q(yz|ab) ] / (m_a+m_b+m_c)
    Q(xy|bc) = [ (A2_x E_b + A2_b E_x) D3(cyz) + (A3_y E_c + A3_c E_y) D2(bxz) ] / (m_x+m_y+m_b+m_c),   D = the bracket of T_pair for that trio

It is all that the exact fourth-order series has beyond pairs: equal to rounding on nets of 3, 6 and 10 (chk1), same-trio repeats included. Rate of loss of one swirl under a constant push: same graph with that swirl frozen (chk4, equal to rounding).
**Fluid, infinitely many partners** (both flow directions, tensor couplings of Navier-Stokes, k = p + q, inner wave l free):

    dE_k/dt|_pair = c^2 1/2 Int d3p A.T_pair,   dE_k/dt|_ring = c^4 1/2 Int d3p Int d3l A.T_ring(k,p,q; l)

Count checked against the full real-variable net of a small lattice (chk2, rounding). Repeats of one trio have measure zero: they are the 1/N part. The staying part is the l-integral, with its signs.
With share s = c^2 J_k/m_k (loss by partners over whole loss, mean over waves), **ring over pair hand-down = g s, g = [H_ring/H_pair]/s**, one power of s relative to the hand-down (s^2 absolute). One ring direction per wave and points in space (earlier test) have a quarter of this g at equal share
(half from one direction, half because there each trio is met by two waves of the same length and direction only once per pair of points; my count, to be read as a remark).
**Slow carrying.** A slow wave d linking two legs turns the phases of all three legs of a trio: rings of pure carrying = + D sum_j (k_j.V)^2/M^2, memory shortening in the pair graphs = minus the same (chk4: 1 to rounding). So rings minus the pure-carrying ring is what is left if the memory is
read on the moving fluid. Derived for slow and long waves only; for like sizes the split is a convention, so three cuts are shown (d below 1/2, 1, 2 of the shortest outer wave).

## 2. Ring integral by random sampling (`mcg.py`)
(a) A3: band 1..3, rates k^(2/3), energy 1 below 2 and 0.1 above, hand-down = gain of waves above 2. S2, S3, S4: bands 1..2, 1..3, 1..4 with energy per wave k^(-11/3), rates k^(2/3), hand-down across 1.5, 2, 2.4. 4 million shapes each. Given: g, loss-rate g, split by longest/shortest wave of the ring.
Also g with energies and total losses taken from the whole-memory pair closure of the boxes in 3 (prediction for 3).
(b) W: endless range, energy k^(-11/3), rates a k^(2/3) read on the moving fluid (share 1). Pair flux = epsilon fixes a from the constant C; ring/pair = I4/(e^3 I2^3), e = C/4 pi, with C = 1.72 (the published pair theory's own number, nothing chosen). Split by size ratio up to 64, raw and net of carrying. 20 million shapes.
Two ways: two seeds; I2 against the published eddy-damped value (rate 0.37 at C = 1.4 means I2 near 30; within 25%).
Asked error: 0.02 in ring/pair at share 1, else "can't tell".

## 3. Boxes: every wave of a periodic box in the band 1..3 (units of L), both directions, exact couplings
| L | 1 | 1.5 | 2 | 2.5 |
|---|---|---|---|---|
| waves; partner trios per wave | 122; 27 | 370; 73 | 898; 190 | about 1800; 370 |
| time summed over 16 copies | 3000 | 1200 | 500 | 300 |
| sign draws | 4 | 4 | 3 | 2 |
Net A: loss k^(2/3), feed 1 below 2 and 0.1 above. Net B (falls like turbulence): loss k^2, feed 1 below 2, none above. Shares .5, .7, .85, and .95 if the pair closure can be solved there. Seeds 1, 2, ... None dropped. Step 0.3/(c k_max u), halved once per net type.
**Scrambled:** one random sign per trio of waves: same pair closure, coherent rings gone, repeats kept.
**Two errors.** Q1: h of the pair closure with the same feed. **Q2: h of the pair closure with the energies of the run put in.** At high share Q1 is held by the supply (seen in the pilot), so Q2 is the one that can kill; both are given and the larger counts.
**Estimator, fixed:** D(L) = ln(h_run/h_pair) with true signs minus the mean of the same with scrambled signs. **Staying part = inverse-variance mean of D at L = 2 and 2.5.** Second way: constant of the fit D = D0 + b/N over all four L; third: ln(h_run/h_pair) itself with true signs, fitted the same way. Error from 5 parts of each run and from the spread of the draws.
**Test works** if the scrambled column has a fitted constant below 2% (this is the random-coupling model, for which pairs are exact at infinitely many partners: the published model the line must not kill) and the error of D is at most 1.5%.

## 4. Reading at the highest share reached, net with the larger |staying part|
| Outcome | asks | means for a pair closure |
|---|---|---|
| small | below 5%, by both of the first two ways within 2 errors | like-sized rings are no reason to go beyond pairs; its misses must come from elsewhere |
| matters | above 15% | no pair closure can be right to better than that; rings must be in the equation |
| between | else | pairs are usable, but a benchmark band under this size can't be met for the right reason |
| can't tell | test doesn't work, or the two ways differ in outcome | |
The same limits are read on (b), as a hint only: it is leading order at share 1. The leading order is trusted at share .5 if it agrees with the box within 30% or 3 errors.
A failure hits the form "pairs only", never the claim that memory comes from partners. **Not covered:** main flow, walls, very unlike sizes at full strength, intermittency, inertial range at high Reynolds number.
