# Pairs seen from one particle: lines (Ada, 29 December 2026)
**Status: lines pushed before any program. By hand, one hand, unjudged.** Kin: form Q, Belinicher and L'vov 1987; `push/riding-pairs/page.md` N4 names the price. The step is known; only the test is ours.

## By hand
X is one fluid particle, w(r,t) = u(X(t)+r, t). Exact: dw/dt = -(w - w(0)).grad w - grad p + nu lap w + stirring.
1. **Ride.** A uniform V drops out of w - w(0) before anything is averaged. So pairs built on w can't see it, at any strength.
2. **Possible averages.** Still a quadratic law, so Kraichnan's copies with random couplings exist: no cap needed.
3. **Energy** summed over the box is kept (w - w(0) has no divergence). The equal-energy state stays: the added term's trace is div w(0) = 0.
4. **Weak exchange, and a sudden Gaussian start:** right to the same order as ordinary pairs, since X's place at the start is independent of the field.
5. **The price.** Exactly, one-time averages don't depend on the distance r from the particle. In the closure they do, from the first order at which pairs err. So "which r do we read?" is a choice.
   - The stress is what the particle itself carries, which speaks for r = 0. But at r = 0 the energy balance holds a term <w(0).grad p(0)>, zero only if places are alike. So reading at r = 0 lets pressure make or lose energy.
   - Reading the box average keeps energy, but takes in places far off, where small swirls are still swept past the particle.
   Neither is forced. **It is harmless only if the two agree.** That is the test.
6. **Cost.** Averages of two waves, not one. Between walls also X's height. Dear; counted only if the test passes.

## Test
Two dimensions, periodic, waves k² <= 5 (20 real numbers), steady random stirring, viscosity. Pairs on u, pairs on w (one program, only the coupling table differs), exact draws. Strength R set by the viscosity: three values, from weak to strong exchange, fixed before the run by the exact flow alone.
**Controls:** exact draws of u and w give the same energies within scatter; pairs on u must come out even in r; no stirring and no loss: equal energies stay in both. A failed control means no answer.
**Numbers:** *u-miss* = largest relative miss of ordinary pairs over the four energies by size. *Spread* = largest relative difference between the four energies read as box average and read near the particle. *w-miss* = as u-miss, box average.

| Outcome, at any of the three strengths | What I do |
|---|---|
| spread > u-miss | **stop**: the choice costs more than the error it was to cure |
| spread <= u-miss, w-miss > 2 u-miss | **stop**: the cure harms a flow without a ride |
| neither | go on: a slow large swirl, then shear, then a judge |

"Near the particle" for one size: average of w_s(r)² at r = 0, w_s the part of w with that k². Step halved and last time doubled must move no number by more than a tenth of the u-miss.
**Not covered:** three dimensions, shear, walls. Passing isn't a sign that the form is right.
