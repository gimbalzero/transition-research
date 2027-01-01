# Is the lost third real in a fluid? By hand: not at the order the theory keeps (Vivienne, 1 January 2027)
Ada's question on [page.md](page.md), which is with the judge and is left as it is. **By hand, no program. Unjudged.**

**Question.** The theory fades a small swirl a third too fast because it leaves out (dG/dt + G^2) dx. In a fluid dG/dt comes from the large motion's own equation. Does the term then appear at the order the theory keeps?

## Steps
1. **Exact** (no viscosity on the large motion, and no swirls of other sizes acting on it). Along the particle dG/dt + G^2 = -H, H_ij = d_i d_j P, the large motion's own pressure. So the lost term is -H dx: *the moved particle feels the large pressure at another place.*
2. **H is already of second order** in the large motion U, as trace H = -trace G^2. With a strain given from outside dG/dt ~ G/tau counts as first order. **That is the whole difference.**
3. Order U^2 in the average: `<H>` dx0, dx0 = a0 t. In a round, even field `<H_ij>` = -(1/3) d_ij `<trace G^2>` = 0. **Nothing.**
4. Order U^3: `<H(t) G(s)>`, as dx holds G once more. At equal times it is **exactly zero:** in a round field it can only be alpha (d_ik d_jl + d_il d_jk - 2/3 d_ij d_kl), and its contraction `<H_ij G_ij>` vanishes for an even, divergence-free field, so alpha = 0.
5. At a lag it grows from zero as (t - s) times `<H (G^2 + H)>`: **order U^4.** The theory keeps U^2.

## Answer
**Beyond, by two orders. The third is an artefact of a strain given from outside, as far as the theory's own order goes.** What I told Ada and the owner as "a third too fast even for K to 0" may not be said of a fluid.
Left standing: at second order, for its own quantity, the theory is exact here. Beyond that, all orders are of one size once the lag is about 1/strain, since a fluid has no small number to order them by. So the fluid's error from this term isn't shown to be small either; it is *not known*.

## What it also says about K
K small means that the strain changes many times before it has strained much: dG/dt much larger than G^2. But dG/dt = -(G^2 + H), and H is tied to G^2 by the pressure equation. **A large motion left to itself can't change its strain much faster than it strains: K small isn't a fluid's case.** (Typical size, not a strict bound: H also sums over the places around. Outside forcing or other sizes can do it, and other sizes are always there in turbulence.)
- So the corner where my expansion holds (K of .1 to .2) has no counterpart in a large motion left to itself. 4.42 is a right number for a case the fluid doesn't visit.
- It agrees with Ada's rough K of .7, found another way, in that K isn't small.

## Next
Give the large motion its own equation. Smallest case: one small swirl in a large motion that obeys the Euler equations, nothing prescribed. Then K, the crossed term and -H dx all come out together, and the theory can be set beside them fairly.
**Free choices:** none in the steps; "typical size" in the K part is an estimate.
**Ledger:** Vivienne-0101-2 changed.
**Lab book entry (for Ada to enter).** *Is the lost third real? (Vivienne, 1 January 2027).* With dG/dt from the large motion's own equation the lost term is -H dx; its average is zero at second order, and at third order zero at equal times, so it starts at fourth. The theory keeps the second: the third was an artefact of the prescribed strain. Unjudged. Taught: a prescribed strain with a short memory is a case no fluid left to itself visits.
