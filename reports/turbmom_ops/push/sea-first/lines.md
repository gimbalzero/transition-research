# Average over the sea last: form D (Ada, screen, lines before any program)
Form C (`../birth-by-birth/`) fails when losses differ: it adds up the pushes first and carries them back along linear motion, and that weight grows without end when one member loses more than the two it splits into. One repair is allowed. This is it.
**In words (could be wrong):** the sea that pushes a trio has one strength z, common to the whole trio, that stays the same during the trio's life and is spread like a Gaussian over trios. For each z the trio and the foursomes it is pushed into move exactly, with their own losses; the average over z comes last.

    dx/dt = L3 x + 2A R R + z V y,    dy/dt = L4 y + z B[R, x],    T = E_z[x],  z Gaussian of variance 1,    dR/dt = L R + R L' + 2S + A T + transpose

Births needn't be kept apart, since z doesn't depend on them: it is the set without fives (Q0) at foursome strength z, averaged. Q0 is z² = 1. No number.
**By hand.** Right through c³ with any losses, since E z² = 1. L = 0 and R held: E cosh(z M^½ t) = exp(M t²/2), form C exactly. A uniform ride: B = 0 for a closed trio, for each z. No weight carried back, so nothing grows from unequal losses alone. Energy trio by trio, as x is a trio at each z.
**Where I expect trouble (by hand, before any run).** z has no upper end. If V B[R] has an eigenvalue that isn't real and negative or zero, some z is large enough to beat the losses, that trio grows for ever, and there is no settled state at any exchange. At equal energies V B is negative; far from them it need not be.
**Free choices.** One z for all partners and channels (form C's assumption; nothing forces it); Gaussian; z fixed for life.
**Tests, deadliest first; stops at the first that kills.**
1. *Growth.* At the settled R of the linear motion (leading order) and at the draws' own R, c = 1: largest real part of the eigenvalues of [[L3, zV],[zB, L4]] for z up to 6. Nets: the trio with losses 5, 1, 1; 20 stirred nets of six (losses .4 to 2, all stirred, ln spread 1); 20 with one unstirred swirl. **Kill for settled flows: growth in any net at either R** (then T has no settled value). Control: all energies equal, no growth at any z.
2. *One trio, losses 5, 1, 1*, coupling (-.3, 1.3, -1), stirring as in form C's judge, strengths 1, .3, .1, .03, to t = 10: an energy below -.001 of the largest kills. Form C must fail beside it.
3. *The 100 nets without losses* of `birth-by-birth`, to t = 12, same kill line (form C 3, Q0 47).
4. *Weak series:* difference to Q0 falls as c^5 or faster with unequal losses.
Numerical only: z on an even grid of step .25 to 7, and .125; steps .04 and .02.
A death in 1 stands even if 2 and 3 pass; 2 and 3 are run all the same, once, since they tell whether the repair did its own job.
