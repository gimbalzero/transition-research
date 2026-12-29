# Card C
Numbers are rough, one hand, not checked.

## Claim
Pressure and tilting leak nothing when X is linear; only its bending does.

## Picture
The card doesn't say.

## Forms
Under the flow's map X each wave becomes exp(i k.X); k+p+q=0 keeps phases in step under any map, so only each leg's content can leak. Loss means what cannot be had back from the carried waves when the carrier is known; pressure ending v's memory in uniform shear is mix, not loss.

The connection F^-1 grad F (F the map's gradient) is zero exactly for one linear map, and unchanged by a common one. Price: F differs from place to place.

One link k to k+d, carrier amplitude v. Exact operator minus local-linear (at k+d/2):
R = -(d.a)(k.v) P_(k+d) d / |k+d/2|^2 ;  <|R|^2> / <|v.k a|^2> = .35 (d/k)^4.
So loss goes as (d/k)^4 against sweeping, (d/k)^2 against strain.

- **F1, a law per link.** Theta_kpq = 1/(eta_k+eta_p+eta_q), eta_k = sum over carriers of <R(t)R(s)> integrated over the common past. No constants. Fails as a full rule: for carriers finer than the trio it charges nothing (<|R|^2>/<|B|^2> [B unclear in the card] = .02 at d=4k, 5e-6 at 32k). Usable only for d much less than k.
- **F3, neighbourhood.** eta_k = sum_d w(d/k) k^2 <v v>, w = direction average of (1-cos d.r)^2, |r|=1/k: second differences across the pattern, zero for any linear flow. w = (d/k)^4/20 small, 1.5 large; settles at both ends.
- **F4, carried map at each place (exact, not closed).** Keep the three legs in their own labels; the only loss is the commutator of pressure and viscosity with the bent map. Holds the test below.

No loss (R, w, connection vanish) in uniform ride, shear, strain or rotation. Coupling zero: linear answer. Viscosity: factor exp(-nu int k^2), not a carrying loss. Zero stress, walls: not treated (at a wall the bend across a swirl no smaller than its distance is not small). 2-D, 3-D: same operators.

## What it says about being carried
- **Very slow large carrier:** costs the trio (here) an amplitude miss of about 0.45 (d/k) S t at first (loss as (d/k)^2).
- **Like-sized one:** a real loss with no short law (at d/k=.58 the miss is still two thirds of the translation-only one).
- **Lasting streak:** a very long one costs nothing for its length, only for its cross-wise bend, and that miss grows slower than t (d/k=.036: .018, .057, .078, .104 at S t=1,4,8,16).

## Rows M1 to M8

| Row | F1, F3 (history kept) | F4 |
|---|---|---|
| M1 | passes, can't fail | passes, can't fail |
| M2 | passes, can't fail | passes, can't fail |
| M3 | passes, can't fail | passes, can't fail |
| M4 | passes, can't fail | passes, can't fail |
| M5 | passes, can't fail (rate from present spectrum: FAILS, rate jumps) | exact identity |
| M6 | can't be tried | can't be tried |
| M7 | passes, can't fail | passes, can't fail |
| M8 | can't be tried | can't be tried |

Age-zero warning: not checked.

## Unknowns taken and given
F1, F3: per wave an average and a two-time rate, about N of each, for about N^2 trio memories. F4: more unknowns than the flow.

## Choices, and what forces each
- F1: Gaussian-like closing; midpoint k+d/2 (forced by linear-map covariance, from memory); mean gradient put in carried waves. The card doesn't say what forces the first and third.
- F3: r. Nothing forces 1/k against pi/k, and w(1) goes from .044 to 1.5 (34 times).
- F4: the card doesn't say.

## What was run
Exact linear inviscid waves, |k|=sqrt3, in the steady shear U=(S/d) sin dy: an endlessly long, lasting streak.
- Miss of "moved and strained by the local gradient", S t=1: d/k = .58, .29, .14, .072, .036, .018 gives .242, .135, .071, .036, .018, .0090: proportional to d/k.
- "Moved, not strained": .36 to .38 throughout.
- Best single amplitude for the whole box: .347 throughout (d/k .14 to .018).
- Refined at four points.
- F1: at d/k = 2.3 to 9 the local map misses .43 at t=1, worse than translation alone (.37).

With E(d) ~ d^-5/3 the large end settles with no border: carriers below k/4 give 1% (16% if strain counts). Ninety per cent comes from d in (k/2,k), where the expansion does not hold.

Pairs with whole memory: not run. All energies equal: does not apply. No figure here is closeness to turbulence.

## Surprising prediction
Small turbulence in a steady sinusoidal shear, each trio moved and strained by its local gradient: at fixed S and t, halving d quarters what the carrier costs; the strain rate that eddy-damping rates add costs nothing by itself. Slow straining and merely sweeping carriers look alike.

## What would count against it
Core: a cost along local maps not falling with d/k at fixed strain (not seen in the linear test; swirl on swirl untried). F1: already fails for fine carriers. F3: two defensible r differ. F4: closing it.

## Weakest point
With three numbers per trio, what the usual closure keeps, a slow carrier's strain is lost in full: one amplitude for the box misses .347 at S t=1 at every d/k tried. Averaged over a random instantaneous strain a leg's own reading falls by .032 (S tau)^2, again with (d/k)^0 (S^2 = <A:A>). The claim is true place by place and has not been shown to survive averaging into an equation. Second: where it is sharp (d<<k) it moves about 1% of the Kolmogorov-range sum.
