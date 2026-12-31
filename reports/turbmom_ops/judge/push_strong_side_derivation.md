JUDGE REPORT  mode=DERIVATION  item=`push/strong-side/`  commit=3ddabf3a  (Theudelinde, 28 December 2026)

# VERDICT: UNSOUND in its main claim. Counterexample (6) breaks two exact demands, one of them in the page's own table. (1) to (5) are SOUND WITH LIMITS
"At least one free function" isn't shown, and "this route can't work" loses its argument. Neither is refuted.
[H] by hand, [K] own program, [R] replayed.

## (e) The counterexample: UNSOUND
**1. [decides] Basis and copies [H, K].** Turn each pair of twins in two copies of one trio by 45 degrees. The result is again a net of the page's kind: four trios, couplings A/sqrt2, zero sums (fields agree to 1e-16). Each has T/sqrt2, so x becomes x/2. T^g feeds swirl k by A_k T (1+g(x)) in one basis, A_k T (1+g(x/2)) in the other. One flow, two answers, unless g(x) = g(x/2) = ... = g(0) = 0. The table calls "basis, copies" exact; the list under (6) drops both without saying so.

**2. [decides] An unstirred swirl, already at weak exchange [H, K].** For swirl k with loss d_k, as c -> 0:

    T = c A_k R_p R_q/(d_k+d_p+d_q),   R_k = c A_k T/d_k,   x -> d_k/(d_k+d_p+d_q)

Exact moments confirm x = .3333, .6667, .0909. So "x ~ c²" needs every leg stirred. Otherwise T^g is wrong at *leading* order, for x anywhere in (0,1). In a flow fed by a mean gradient no swirl is stirred.

**3. [decides] A fast swirl with varied stirring [H, K].** Its trio average doesn't depend on its own stirring: at loss 200, T stays at 1.480e-3 while x runs from .99 to .004. T^g changes. Such a swirl can be hung on legs p, q of any trio, and its x reaches at least that trio's (Cauchy-Schwarz). So g vanishes on the whole reachable range (m_t = 1).

| demand | T^g |
|---|---|
| amplitude, arrow, energy, relabelling, uniform ride | kept |
| side by side | kept in a fixed basis |
| **basis, copies** | **broken** |
| weak end, all stirred | the two known orders need g ~ x³ or flatter; the page gives no n |
| **weak end or slaved, one swirl unstirred** | **broken** |
| equal energies, (3) | kept: T ~ 1/c, x ~ 1/c² |
| stopping | kept, as an identity |
| slow ride | plausible for smooth m_t, not shown |
| constant hand-over | kept; "(1+g)^(-2/3)" should be a weighted mean over shapes |
| order | an identity for any T with its own R |
| start in time | not treated: settled states only |

**R** isn't the same: T^g has its own, not worked out; "positive for small g" is a sketch, and possible R in a march is open.

**One net or all?** Not the same. On one net, in one basis, all swirls stirred, I found no break. A closure is one rule for all nets, and the relations *between* nets (copies, turned basis, an added swirl) kill (6). T^g also contains the exact T, which nobody has: it could show a list of demands incomplete, never supply a closure. For a flow nothing is shown: x isn't written between walls or for a full R.

**What follows.** This (6) is dead, not every dressing of T. I haven't shown that another survives, or that none does.

## (a) Table: SOUND WITH LIMITS, incomplete
- Amplitude, arrow, energy, uniform ride: right.
- [limits] Order is wrong for the stirred nets that define T: there sum b^H T = -tr L - tr(Q R^-1) [H].
- **[decides] Exact demands left out:** the weak end (four own losses, judged; the next order, a hint); slaved and unstirred swirls; second order in time after a start as strangers; sum b^H T >= 0 when settled under white stirring, and its time integral after a Gaussian start.
- [limits] "Basis ... not its size" is false: basis fixes g here.

## (b) (1) to (3): SOUND WITH LIMITS
Re-derived [H]: density, a_i, sign, 1/(c th), common s, symmetry of X. Needed: energy alone kept, mixing on every shell, finite X.
- Net 1: "closes in" is fair; three of five draws are still 2.8 to 3.1 standard errors off at c = 32.
- **Net 2, carried further [K]:** the growing entry of X levels off near 7 to 10 from age 80, so age 40 was too short. The prediction then scatters: swirl 1 from 5.0 to 6.4, swirl 4 from 1.8 to 5.4. Draws at c = 128: 5.69, -.36, 1.76, 2.40, -2.63 (± .09 to .28), broadly within that scatter. Nothing against (3), no sharp test. (3) stands as a derived formula, supported on one net.

## (c) Lone trio: SOUND. Shear sentence: OVERSTATED
- T/S ~ 1/c with S finite: right. It excludes T = Theta(shapes) S, Theta > 0, for a *lone* trio only.
- u -> u/c is exact at fixed mean gradient, so c is no knob. **[limits]** "No strong limit" doesn't follow: viscosity against gradient stays a knob, and leads to the page's own end (b).

## (d) (4): SOUND WITH LIMITS. (5): SOUND
- (4) holds where A_rr can be inverted. Read as an identity it selects nothing.
- **[limits]** Read as "the *same rule* must hold on the reduced net, with what is left out in a stated simple form", it does select: section 2 excludes B and Legs that way. The short sentence needs its reading attached.
- (5) by program [K], a fast pair on each leg, fast loss 1, 10, 100, 1000: B/exact = 3.7, 11, 36, 113; 1/(tau sqrt f) = 3.6, 12, 37, 115.
- [limits] "One at a time downwards" needs small **and** fast, sizes far apart, and small swirls whose strength doesn't answer to the kept ones; a cascade doesn't give the last. "Not upwards" is right.

## (f) Yardstick: SOUND WITH LIMITS
- Valid as a linear response. The exact matrix is th² X^-1; the page omits th² [minor].
- **[limits] It can fail a closure that is good elsewhere:** few trios, near rest, no cascade. A miss kills only a claim to be exact there.
- Fix beforehand: nets and number of trios, a test of mixing, last age, errors of X *and* draws, the measure over directions, the line, what a miss means.

## (g) Page and programs: AGREE
Tables match; all three logs replay except run times [R]. (6) has no program.
**Choices not owned:** white stirring as what defines T(R; L); m_t ("a cube as large as the trio" is ambiguous for long trios); the basis that says what "one trio" is; g's order at zero; one set of d, q; basis and copies dropped from the check.

## May be said
- "On a finite net that keeps only energy and mixes, strong exchange leads to equal energies, with a first departure fixed by undisturbed motion (by hand; supported on one made-up net, not contradicted on a second)."
- "Beside small fast swirls form B's rate is too high by 1/(tau sqrt f), without bound (by hand and on one made-up net)."
- "That the exact answer doesn't depend on where the ladder is split is an identity and selects nothing by itself."
- "For a lone trio at strong exchange, T = Theta S with a positive Theta made only of shapes is wrong."
- "Whether the known exact demands fix the closure is open."

## May not be said
- "Every demand listed still holds"; "at least one function stays free" (`theory_book/README.md` line 109 says both); "demands sieve, they don't build" as a finding.
- "This route can't work", or that it does.
- "Unstirred shear turbulence has no strong limit to build from."
- That a miss at equal energies kills a closure for flows.

## Not checked
Papers, novelty; slow ride of T^g; real waves, walls, helicity; other dressings; the foursomes order. `verify_logs.py` can't take .txt programs; I ran copies. Slip: a replay went to the background, so two processes ran for about a minute, not one. No refusal, no closed file opened, repository unchanged. Beside this report: `six.py`, `fast.py`, `longx.py`, `longc.py`.
