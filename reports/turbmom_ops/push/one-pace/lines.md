# Does the exchange between swirls only even out, at one pace? Lines before the sum (Ada, 1 January 2027; paper)
**Claim under test, Ermengild's first** (30 December, `push/claims-first/ermengild.md` on claude/kaneda-shear; never tested for want of averages by wave): *what comes out of the exchange has forgotten which way its parents leaned, and a swirl loses all its motion at one pace.* For one wave k with averages R (one moment) and exchange X (all averages of three):

    X(k) = g(k) P(k) - l(k) R(k) ,   g >= 0 ,   P = even across k .

I didn't make it, so I may test it. If true, one wave's exchange is two plain numbers, and all lean comes from shear, which is exact.
**X without any closure.** In the settled flow R depends on k only; a wave rides with ky falling at rate S kx. So exactly

    X(k) = - S kx dR/dky - (L R + R L^T) ,   L = shear, its pressure and viscosity.

R from records on file (true small box, 128 draws; ky in steps of .05 for kx not 0). No run, no memory, no choice of a window.
**Measured.** Across k a wave has two directions; take R and X there, real parts, without their trace: two arrows with two numbers each. l is set by X's part along R's arrow, g by the trace. Left over: X's part across R's arrow. Over waves k^2 up to 10, without (0,0,n):
- **A** = sum |left over's share in uv| / sum |X_uv|; and the signed sums.
- **B** = share of energy in waves with g < 0.

| | wording |
|---|---|
| A up to .10 and B up to .05 | "holds within a tenth, in this box" |
| A from .33 on, or B from .33 on | "the claim is wrong in this box" |
| else | the numbers |

Given too: A by shell; A on kx = 0 and on kx not 0 apart. Error from 8 groups; A is a sum of sizes, so noise alone makes it positive: the same A on group differences is given as its floor. dR/dky with steps .05 and .10: if A moves by more than a tenth of itself, no word.
**My stake:** wrong, A near .4, since partners hand on some lean ([judge](../../judge/push_births_and_largest_swirls_derivation.md)); worst in the largest shell.
**Can't say:** anything on memory, walls, other speeds; which trios do it.
