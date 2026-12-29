# Can "swirls let go of the momentum they carry" be put back without a free number? (Solvor, 29 December 2026)
**Unjudged.** On paper, with one small calculation ([program](programs/family.py), [log](logs/family.log.txt)). Asked by Ada. The list is version 3's (`push/v3-motion/demands_wave_on_wave.md`, `claude/v3-motion`, unjudged), numbered 1 to 10 as there.

## Answer
1. **As a plain loss it breaks demand 1 at once:** -u/T takes energy out of the waves and gives it to nobody. It breaks 3 as well if T is finite for a wave length that is alone.
2. **With the energy handed back, no demand breaks it, but none fixes its size either.** The list lets through a whole family of exchanges with a free number (below). So the list can't supply T.
3. **The one way without a number that we know is a closure in pairs,** where the partners' own motion sets the memory. That is version 2, not a version of its own. On this split it also has to pass demand 10, and I see that only where the box is endless; there the streaks' share is zero and version 4's split has gone.

So version 4 can't put this back by itself. *Not claimed:* that no other way exists.

## The list, checked against section 2 of [page.md](page.md)
- It agrees with what I had, and has more. **One demand is missing. 11, helicity:** the volume integral of w'.N is zero, w' = curl u'. Reason: (u'.grad)u' = w' x u' + a gradient; w'.(w' x u') = 0; the part even along x meets no w'; the gradient leaves only the normal part of w' at the wall, zero under no slip.
- **7 needs care with averages.** N is quadratic in u' at an instant. A rule for its *average* may go as energy to the 3/2 (memory set by the waves) or squared (memory set by the mean's shear or viscosity). Quartering isn't a test for it.
- **4 fixes the size only for very long partners:** they must carry with weight one. It says nothing about partners of like size.

## The family (demands 1 to 8, 10 and 11 hold; 9 as far as it asks anything)
Weight each trio of wave numbers along the stream, k = p + q, none zero, by

    g = 1 + (c-1) 2 min/max of |k|, |p|, |q|          any c >= 0;  c = 1 is the flow
    N_k = -P sum_{p+q=k} g(k,p,q) (u_p.grad) u_q

- *1, 11:* g is the same for all three legs, and each trio keeps energy and helicity by itself. Computed: sums zero to 1e-15, while N differs from the flow's by 42% (c = .5) and 83% (c = 0 and 2) of its size, and the payments between lengths by about a factor 2.
- *2, 3:* the pairs are the same as in the flow. Computed: a lone length drives only its double.
- *4:* a uniform speed isn't in N. A partner much longer along the stream has g near 1. With (2 min/max)^2 in place of 2 min/max its squeezing is right at leading order as well.
- *5, 6, 7:* turning isn't in N; g is blind to shifts and mirrors; N stays quadratic.
- *8:* g doesn't depend on height, so no slip and no flux stay.
- *10:* g is a fixed smooth function of the waves along x, and is 1 as soon as one leg is even along x. So the averaged flow's own equation is untouched and the whole is one system without L in it; its averages need not know L any more than the flow's do.
- *9:* energy is only handed on, so in a steady state all that is fed becomes heat.
- *Averages stay possible,* since it is a real motion.

**What it does break:** turning the axes about any line that isn't normal to the wall or along the stream, and Kelvin's theorem (the flow's vortex lines move with the fluid). The list has neither. So a further demand worth adding is that second one. Our record says it gives no lifetime by itself (`theory_book/README.md`, section 3).

**What isn't shown:** that the mean flow changes with c. If it doesn't, the free number is harmless; no run has been made. Weighted trios are known in print for box turbulence (named in `judge/round_4_proofs_derivation.md`); our earlier family kappa/c broke demand 4, this one doesn't.

## Choices
The weight is made up on purpose, as a counterexample. It is no proposal, and no number of it goes anywhere.
