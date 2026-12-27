EXAMINER REPORT  mode=LINE  commit=5f458147285d488d8c3dbc3d166aa3fdb865dd94
# Lines: rings and memory corrections in one integral, over a wide range of sizes (Hiltrud)
**Seen before these lines:** endless-partners (report, addendum, book entry, programs), next-form and paths-to-places pages, one ruling. My own checks, no production number among them: `chk_net.log` (graphs against exact series of small nets, equal to
rounding; slow wave: ring + place legs cancel, what is left falls as d^2), `chk_kern.log` (fast program against the slow one), `lra.log` (closure M solved in the endless range: constant 1.724, published 1.72), `fit.log`. The fourth-order integral hasn't been run in any form.
**Known, so not a blind matter:** the published constant of M lies near the measured one, so a total far from zero would have to be undone by higher orders.

## 1. The object
Energy handed over, T(abc), energies held at their exact values, G0 any zeroth memory, C0 = E G0:

    exact, order c^3:   T4 = ring + sum over the three legs of [G0 Sigma G0 in the leg's answer; (G0 Sigma C0 + C0 Sigma' G0 + G0 N G0)(t) - (same at 0) G0(t) in its two-time average] + (back-subtraction of G0's own rate)
    closure P (places, whole memories): the same without the ring. Exact - P = ring alone.
    closure M (paths; next-form (3)-(5), no main flow, no viscosity): legs -G0 int h, h = 2 sum_q (k.c_q k)|P_k q|^2/2|k+q|^2, + the same back-subtraction
    Exact - M = ring + sum legs(places) - sum legs(paths)

The back-subtraction is the same in both and drops out. All graphs of one ring shape sit on the same four points, so this is ONE integral over the outer trio and the fourth point. Slow carrying cancels in ring + legs(places) point by point once the shapes with the fourth point at the same small distance d from each of the three corners, and at -d, are added: left d^2 (checked). Legs(paths) have d^2 each by themselves. No cut is needed.
**Zeroth memory, no choice:** (I, decides) G0 = M's own solved memory; then M has no correction at all, legs(paths) + back-subtraction = 0, and exact - M = ring + legs(places) - int G0(t-r)(-dG0/dr)... , M's full value being the pair term. Written as three exponentials (miss .0002, flux .01%).
(II, second) G0 = one exponential whose rate is fixed by asking that M's first correction leaves its area unchanged. The rate follows from the energies (rate^2/K = 5.287); no measured constant enters either way.
Spectra per wave: k^(-11/3) decides; k^(-4) and k^(-10/3) as side cases (there no steady state exists without feed; energies are held).

## 2. Readings, for X = (exact order - M)/pair term of the energy handed through one wavenumber, k^(-11/3), memory I, summed over all size ratios
| Outcome | asks | means for our candidate |
|---|---|---|
| small | abs X < .05 | rings are no reason to leave a pair closure on paths, at this order, at any size ratio |
| matters | abs X > .15 | the pair closure on paths isn't right at the next order; being near the truth would rest on higher orders cancelling |
| between | else | usable; a benchmark band under this size can't be met for the right reason |
| can't tell | two seeds or two ways of sampling differ by more than 3 joint errors and .03; or error above .03; or what lies beyond size ratio 64 is over .03 and isn't falling; or a cut is needed after all | |
**What first order is worth:** abs X above .3 = the number isn't to be believed as a number, only "rings and corrections aren't small there". Memory II says how much the zeroth memory matters: if its reading falls in another row, that is reported beside the outcome.
**Loss of one swirl:** at a fixed wave label its loss diverges by exchange with near neighbours already in the pair term when sizes are endless. Two cut-free replacements: (a) the speed at which an extra bit of energy at one size moves down, all else held: energies enter three times here and twice in the pair term, so its ratio is exactly 3/2 X; (b) in bands with a smallest wave, the plain loss.
**Bins:** R = longest over shortest of (outer trio, distance d to the nearest slid corner): 1 2 3 4 6 8 16 32 64 128 256; also d below, between, above the outer lengths.
**Sampling.** Way A: fourth point counted with the summed density of all corners. Way B: nearest corner only, other outer sampling. Two seeds each. Ends out to 1e4 each side; repeated once with other slopes of the sampling density if an end looks heavy.
**Would the line kill a model known to work?** Random couplings (pairs exact): ring's mean is zero, place legs are P's own: X = 0 against P, passes. M itself with constant 1.72 would survive a total X within about .15; it would not survive "matters" at all orders, but it can at one order. So "matters" hits M at this order, not the claim that memory comes from partners.

## 3. Beyond first order (if time allows): every wave of a periodic box in the band 1..6, then 1..8 if speed allows; both flow directions; exact couplings; nothing thinned
Loss nu k^2, feed only at k <= 1.5, nu so that the pair share is as high as the closures still solve. Read: ln(true hand-down/closure's) at three cuts, **the run's own energies put in**, for P and for M, and the same for P with one random sign per trio.
Test works if P with random signs is within 3% at every cut. Same limits (5%, 15%) on M and on P; error from parts of the run and from seeds; if over 3%: can't tell. M's viscous part (next-form (6)-(8)) is left out unless said otherwise; then its size must be named.

Nothing found may set a number or a form. **Not covered:** main flow, walls, intermittency, preferred directions.
