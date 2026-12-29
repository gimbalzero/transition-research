# Two motions of neighbouring sizes, each at its own speed: what can they hand each other? (Ealhswith, 29 December 2026)
**Status: stopped by the stop set beforehand** (Ada: *if the pair needs a width ratio that nothing forces*). Paper only, `HINT`; searched for faults by a colleague (Wulfhere), not judged. The first form, commit c4d2958, held a term twice and several sentences too wide; use this one only.

## 1. The setting, and a choice in it
Exact equations between plane walls. A motion that repeats in two phases, xi = a (x - c1 t) and eta = b (x - c2 t), c1 not equal to c2:

    u = S(y,z) + A(xi,y,z) + B(eta,y,z) + M(xi,eta,y,z),

S = average over both phases, A = average over eta less S, B the like, M the rest. **The split belongs to the chosen pair of phases, not to the motion:** xi and eta - xi describe the same u with another B, another M and another "speed of B". A rule for the pair must be said, for example the pair that remains when the two motions are uncoupled.
Averages are over both phases, which is x and time together. Time alone at a fixed place isn't enough when a c1/(b c2) is a ratio of whole numbers or one speed is zero. In a box a/b is always such a ratio, and M then holds parts with p a + q b = 0: even along x, moving in time.

## 2. What the equations say (exact, for averages over both phases)

    (S - c1 e_x).grad A + A.grad S + grad p_A - nu lap A = - moving part of { A.grad A + [ B.grad M + M.grad B + M.grad M ]_eta }

- A and B never meet without M: [A.grad B]_eta has no moving part, [B.grad B]_eta acts on S only. So on average they hand each other energy through S or through M, in every case. At a single instant in a box that needn't hold.
- M is driven by A.grad B + B.grad A. It can be zero only if that is a pressure gradient: both without rotation, both Beltrami with one and the same number, or both along one direction in which neither varies. No case between no-slip walls is known to us; that there is none isn't proved. Leaving M out is the restricted model, a claim.
- What A, B, M and S hand each other cancels in the sum. Drive and heat aren't in that sum.

## 3. The slip
A beat with p waves of A and q of B is carried past the fluid at p a (U - c1) + q b (U - c2). It stands still where U = (p a c1 + q b c2)/(p a + q b): between c1 and c2 for p, q of one sign, *outside* them for opposite signs, nowhere if U doesn't take that value, and at no height if p a + q b = 0.
For neighbouring sizes in a logarithmic layer the slip is of the order of the turning rates, whatever y+, so nothing nearly cancels and nothing need sit at those heights. **"Slip averages most of it out" doesn't hold for neighbours; it would for sizes far apart.** *Withdrawn:* "what survives sits at the heights where beats stand still".

## 4. Is the ratio forced?
The two speeds are matched by the freedom to shift the two phases. Nothing found, by me or by Wulfhere, gives one condition more. Motions may exist only on certain stretches of ratio; phases that lock end a family; neither picks a value. In print the ratio 2 comes with a box of twice the width ([Doohan and others 2022](https://eprints.whiterose.ac.uk/id/eprint/190217/)).
In a ladder of such motions without end, even stress gives the constant of the logarithm *once the ratio is given*. **So a free ratio is a free kappa.** That is why this stops here. It isn't a proof that nothing forces the ratio.
**Reopen with** a condition from the equations that a pair, or a ladder, meets at one ratio only.
