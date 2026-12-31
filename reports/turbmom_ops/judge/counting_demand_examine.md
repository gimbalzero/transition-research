**The demand STANDS WITH LIMITS.** The principle is exact in both solvable cases; the equation as printed is wrong: a leading term is missing.

Ebba, examiner, 2026-12-25. Screen-grade. Numbers: `check.py`, `check.log`.

## 1. What it states
Sort the flows by the whole history a(.) of the slice, not its value now. R_a(t) is the small swirls' average, over flows with that history. It is lopsided, and E_a[R_a] = R - Q. With l_a = L_(U+a) - L_U, averaging the page's own equation for R_a gives, outside the slice:

**X[U,R] = E_a[ l_a R_a + R_a l_a^H ] + E_a[ X[U+a, R_a] ].** (*)

The printed equation lacks the first term on the right, the direct work of the given swirls. Equivalent: apply the demand to the whole rate of change, not to X.

First order in Q means second order in a, so R_a is needed to first order in a, *with its history*.

For the flow itself (*) is exact with true conditional averages, at any slice size. But X[U+a,R_a] then isn't that of a flow with an imposed main flow, since fixing a's history also selects small swirls. That step needs small swirls that hardly act back on a, and a independent of their start. A carried scalar meets both exactly. "Large" isn't needed for the sorting.

## 2. Scalar, white in time
Closed equation: dR_k/dt = sum_p (k.D_p.k)(R_(k-p) - R_k), linear in D. Averaging over white a turns the first term of (*) into exactly the slice's share of the sum.
- Both sides of (*) agree **exactly, at any slice strength and wave size, large or not**. Lattice check: generators equal to 5e-16.
- As printed: the left side is the slice's whole effect, the right side zero.

## 3. Large gradient, constant in time
Shear from a Gaussian of variance q; b = the pair's phase rate per unit shear. Exact pair average: exp(-q b² t²/2).
- **(a) White with a chosen time τ:** rate q b² τ instead of q b² t. Fails.
- **(b) Direct interaction (DIA):** J1(2x)/x, x = b t √q. Exact to second order; 0.577 against 0.607 at x = 1.

With a rest plus a thin slice, first order in Q:

| Rest | DIA's slice effect against the demand |
|---|---|
| constant in time too | 1.01, 1.04, 1.22 times too large at x = 0.25, 0.5, 1 |
| white, uniform gradient (strength D0) | too small by (1-e^(-λt))/(λt), λ = D0 b1 b2 (b1, b2: the two points' own rates); 0.11 at λ = 8.75, t = 1 |
| white, lattice waves; slice (1,0) | 11 to 37% off (norm) |
| same, slice (2,2), like size | 5 to 12% off |

The exact average meets (*) each time, so the failure is the closure's. With a white rest, DIA drops the part that acts on both points together; restoring it gives agreement within about 0.1%.

## 4. Does it separate closures?
**At lowest order, no:** a closure with true two-time memory, correct to second order in all stirring, meets it by itself. **At order Q times rest, yes:** it tests how the rest ends a's grip.

**Seventh form; large random turning Ω, isotropic small swirls, U = 0, by hand:**
- *Right side:* turning leaves an isotropic state unchanged (R_a = R), and the memory doesn't contain the main flow. Change: **zero**.
- *Left side:* the direct term is zero too, but the slice's pressure adds h_s = (2/3)<Ω²>s, so a triad gets the factor exp(-<Ω²>s²/2). For a Gaussian triad memory of width τ all transfer drops by **<Ω²>τ²/2** (5% at <Ω²>τ² = 0.1).

It fails. Limit: a homogeneous slice can't be turning alone; it has equal strain. Strain (3/8 of the added loss) also moves the right side; I didn't compute it. Cancellation isn't excluded.

**The page's reasons don't hold:**
- *Prediction 1:* the cause is that the main flow is **absent** from the memory, not that the loss is pressure alone. A pressure-only loss treating U and a alike would pass this turning test. Kaneda's theory and the eighth form: not checked.
- *Prediction 2* doesn't follow: directions can average out over a.
- *Prediction 3* is wrong as stated: a closure blind to turning on **both** sides gives 0 = 0 and passes. The demand tests consistency, not truth.

## 5. Strictest wording that survives
*For a Gaussian slice with negligible back-reaction, a closure's total rate of change of R must equal, to first order in Q, the average over histories of a of its total rate with main flow U + a. The histories have the two-time statistics the closure itself gives the slice; R_a comes from the closure's own equation with that history.*

**Usable** against a closure that claims any main flow, uneven and unsteady included, if the slice is much larger or the quantity passive.

**Unfair:** the printed formula; a frozen in a closure that gives it a short life; R_a set equal to R without proof; start-up compared with a settled state; like-sized slices in the momentum equation; the *true* response on the right (another test); calling a pass evidence of correctness.

**Relatives, from memory:** for uniform a, Kraichnan's random Galilean invariance, which DIA breaks; Ward identities; Germano's identity; cosmology's "consistency relations". Two searches found no gradient version as a demand on closures (no novelty finding).
