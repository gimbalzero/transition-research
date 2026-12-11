# Audition of backlog I11: short-horizon (shear-time) gain

Assigned 2026-12-11 by the coordinator to the former `stability` lead. Sketch lane: every number is screen-grade.
No held-out data. Seed: `lines/stability/STATE.md`, sketch S3 (branch `line/stability`).

## The idea, stated so it can fail

**Seed observation (screen-grade).** The optimal linear energy gain over a short horizon (about 2.5 half-width
times), with the similarity eddy viscosity on the disturbance, gave round/plane about 0.82-0.86 and wake/jet about
0.85 for every threshold tried. At such horizons the gain is set by the mean profile's peak shear, damped by the
eddy viscosity, and not by its stability.

**Foundation, in one sentence.** The momentum the eddies carry is set by how fast the mean shear can strain the
fluctuations, measured over the eddies' own lifetime, which is short compared with any modal time.

**What it reduces to (paper, before any run).** For a short horizon T, G = 1 + 2 sigma T + O(T^2), with sigma the
numerical abscissa of the linear operator: the largest instantaneous energy growth rate, max over disturbances of
<u, Lu>/<u, u>. Inviscid, sigma = max|dU/dy| / 2. So the short-horizon criterion G(c/S) = G* reads
S = 2 c sigma(R_T) / ln G*: in a self-similar flow the spreading rate is proportional to the peak shear in
half-width units, reduced by eddy-viscous damping of the most strained disturbance. Peak shear times half-width
over the velocity scale is 0.68 (plane jet), 0.67 (round jet), 0.71 (wake): nearly the same, which is why the ratios
come out near 1 before damping and near 0.85 after.

**Honest reading.** As a spreading-rate rule this is close to "S is about the same for every self-similar layer in
half-width units", which the public jet and wake bands nearly allow by themselves (a constant S = 0.100 sits in the
plane jet, round jet and wake bands). The ratio rows therefore test it weakly. It is also close in kind to Prandtl's
1942 free-shear eddy viscosity (nu_T proportional to width times velocity difference), with peak shear times width
in place of the velocity difference. The prior-art check must say how close.

## Scale source (backlog I9 / scout I8) and the entry exam, said up front

I8: a rule whose only time scale is 1/S (local mean strain) leaves the log-layer shear undetermined. A shear-time
rule that uses the *local* strain is exactly that class, so a local version is dead in the log layer by I8. The
version above escapes I8 only because sigma is an operator of the whole mean profile (I8's sources 3 and 4) and the
length is the layer width. In a channel or pipe that gives one eddy viscosity for the whole section, of order
h^2 sigma, with sigma dominated by the wall shear: no logarithmic layer (a uniform eddy viscosity gives a parabolic
core), and a friction law that does not follow L2. Wall distance is not used, but nothing replaces it.

**Expectation written before any run: the idea fails the entry exam on paper, and is at best a free-shear-only
spreading rule.** The audition's job is to confirm or refute that cheaply, not to rescue it.

## Kill rule (written before running anything)

The audition ends DEAD if any of these holds:
1. **Entry exam on paper.** No wall-distance-free construction of the eddy viscosity from the short-horizon gain
   produces a logarithmic layer in the channel. Test: the one construction the idea allows without a new choice
   (the gain-optimal disturbance's own support sets the local length) is computed for the measured channel profile
   at Re_tau 550; if that length does not grow linearly with wall distance across 30 < y+ < 0.2 Re_tau (slope
   within 0.30-0.50, i.e. kappa-like), the construction gives no log layer.
2. **Prior art.** The rule is Prandtl 1942 (or another published global free-shear closure) in substance and that
   closure's known failures include a row of ours; then it is tested as published or dropped.
3. **Free shear beyond the trivial rows.** On the marched rows that a constant-S statement does not pass by itself
   (mixing layer co-flow r_m at r = 0.6 and 0.9; wall jet S and y_m/y_1/2), the rule with the one constant fixed on
   the plane jet misses a band.

Order: (2) when the report lands, then (1), then (3) only if (1) survives.

## Cheap decisive test (the one run declared now)

Test 1 above: optimal short-horizon disturbance on the measured channel mean profile (`data/channel_dns`, Re_tau
about 550), molecular viscosity plus nothing else first, then with the similarity-type uniform eddy viscosity;
horizon swept over 0.5-5 local shear times; for each wall-normal band, the width of the optimal disturbance's energy
envelope versus its centre height. Decisive: linear growth with slope 0.30-0.50 over 30 < y+ < 0.2 Re_tau, or not.
Time box: 2 hours including the solver (the transient-growth code of `line/stability` is reused).
