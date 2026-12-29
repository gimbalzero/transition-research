# Version 2.2's miss in the longest streak: a second hand (Ealhswith, 29 December 2026)
**Status:** paper, one small geometry calculation, no run of any form. Unjudged; Tetta looked for faults twice. **My first answer is withdrawn.** It was pushed (42f65fd2c) before I read section 3f on `claude/kaneda-shear` (838669fd1); Tetta then found that it left out the streak's own u1, and a wrong sign. This page is the second answer, written *after* reading 3f and 3b, so it isn't blind. 3f gives no cause; 3b has a guess (S below).
**In short:** a candidate, not a finding. The drain of the streak's u2 by smaller waves runs partly backwards: the streak's u1 bends those waves too, and they feed u2. That part grows with memory and with the streak's lean. No number in the saved states tells it from its main rival.

## 1. The exact balance
Shear U = S x2 e1, wave k = (0,0,K), viscosity nu, stirring f; p + q = k, so p1 = -q1. Here u3 = 0, and pressure acts on u3 only:

    0 = f - 2 nu K² R22 + X22,        X22 = 2 K sum_p Im < u2(k)* u3(p) u2(q) >

- **S stands in no term**, for k = (0,k2,k3) neither in the balance of the whole cross-shear motion (u2,u3).
- **X22 is no evidence of its own.** Settled, X22 = 2 nu K² R22 - f whatever the closure: "drained too slowly" and "u2² too large" are one statement.
- Shear reaches R22 by two ways: through the partners, and through the streak's own u1, which S makes from u2 (lift-up, so R12 < 0).

## 2. The two closures beside it, term by term
| Term of X22 | Exact | Form (Kaneda's step, shear in full) | Pairs |
|---|---|---|---|
| **gain** g: partners beat into the streak | K² sum C33(p) C22(q) + C32(p) C23(q), kept while the streak remembers, plus ties | the same products with C = G R, on paths | the same with its own C |
| **loss** l R22: the streak's u2 makes a ripple in q, p carries it back | C22(k), C(p), answer of q, plus ties | the same, memories multiplied | the same with its own |
| **return** b R22: the streak's *u1* makes a ripple in q, pressure and shear turn it into u2, p carries it back | C21(k), C(p), answer of q, plus ties | the same | the same with its own |
| the three forgetting *together*; bending beyond second order | in the ties | left out | left out |
| being carried along | cancels among the three | taken out by reading on paths | counted as forgetting |

**R22 = (f + g) / (2 nu K² + l - b).** If only the bottom is at fault, the form's u2² (1.25 of the draws') has it one fifth too small, the pairs' (.89) one eighth too large. The averages can't say whether g is at fault instead. And g may hold a piece of the same kind as b: the streak's own answer can turn u1 into u2 through its loss (not looked at).

## 3. The candidate: the return (L)
**What geometry says** (`streak_22/kernel_both.py`). A weak gradient of the streak acts for a moment on waves much smaller than it; shear, pressure and turning in full, no loss. K22 is the later drain of u2 by du2/dx3, K21 by du1/dx3 (round start; for waves sheared beforehand K21 begins above zero):

| S x age | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| K22 | .27 | .24 | .19 | .16 | .14 |
| K21 | 0 | .21 | .32 | .36 | .36 |

With a forgetting exp(-age/m) **put in by hand** and a lean R12/R22 = -1.39 (the draws' on an older net), the drain K22 + (R12/R22) K21 summed over ages is:

| waves sheared beforehand by | S m = .15 | .3 | .6 | 1 | 1.5 |
|---|---|---|---|---|---|
| 0 | .043 | .057 | .057 | .014 | -.060 |
| 0.5 | .012 | .009 | -.018 | -.079 | -.161 |
| 1 | -.022 | -.043 | -.098 | -.179 | -.275 |
| *without lean: 0 / 1* | *.05 / .04* | *.08 / .06* | *.15 / .12* | *.24 / .19* | *.32 / .26* |

So l and b are of one size here, and the net drain can fall with memory where l alone always rises. *When it falls depends on the waves' past:* from the shortest memory on for waves sheared by 1 beforehand, from .15 on for 0.5; for a round start it rises to .3, is flat to .6 and falls after that.
**It could fit both signs:** too long a memory in the form, too short in pairs, which count carrying as forgetting. *Neither is shown.* A weak hint for the form: with its own rule C = G R, a real motion would need R(t) - G R(s) G^T >= 0; at the worst wave and age it is short of that by 3% of the total energy (last column of its R5 logs). Which wave isn't logged, and pairs' logs have no such column.
**And it feeds itself:** more u2, more u1; if u1 grows faster than u2, more lean, more return.
**Why the streak and not tilted waves.** A tilted wave has terms with S of its own (pressure, turning), which hold its level, and it leaves the net after a few 1/S. A wave with k1 = 0 stays, and its u2 has only stirring, viscosity and exchange. Among those the longest has the weakest viscosity and, on the older nets, the strongest lean.
**Limits.** The real partners are about the streak's size, not much smaller; forgetting is by hand; one wave strength for all directions. The table shows a sign and a size that are possible, not the form's own.

## 4. The rivals
| | Says | For | Against |
|---|---|---|---|
| **S** (Ermengild, 3b) | a strong slow streak is itself a main flow for the waves on it; the closure has it to second order only | the miss rises with the streak | pairs share this lack and miss the other way |
| **T** (mine, first page) | partners share their forgetting; closures multiply it, so l is too small | would lower l in the form | pairs share it too; needs a motion larger than the partners to carry them alike; on this net only the streak and its like could be that |
| **P** (mine) | partners' u3 is wrong | nothing | all waves with k1 not 0 hold the right energy on the older nets (1.02, .99); their u3 alone wasn't read |

L and S don't exclude each other.

## 5. The one number
**I found none in the existing runs that tells L from S.** The runs' output files hold the strengths R wave by wave, not the memory, and the streak's lean and strength rise together with shear. (That R5's files still exist I haven't checked; they aren't committed.)
**The nearest one doesn't decide:** the form's u2² of wave (0,1,1) over the draws', a slow wave with less lean than the streak. L expects some excess, S has no figure for it, and the wave isn't a clean control: its gradient points partly along x2, so its l and b differ from the streak's. On the older nets it is .98 and .93 at shear 1, beside 1.13 and 1.24 for the streak (lean -.9 and -1.0 beside -1.6 and -1.8). Their edge reading was later found wrong.
**The number that would say something, and what it needs:** the form's own b over (2 nu K² + l - b) at (0,0,1), g and l and b summed apart. *Below 1/4:* taking the return away altogether, l and g kept, doesn't bring the form's u2² down to the draws', so the return by itself isn't the cause. A memory that is wrong in l and b together would not be refuted by that. *Above 1/4:* the return is large enough, no more. It isn't in any log; the sums would have to be evaluated again on a settled state, which is for Ada and Ermengild to decide.

**Withdrawn from the first page:** "old ages don't hand motion back" (true of K22 alone); "not one memory too long or too short"; "the shear reaches R22 only through the partners"; the sign in the gain; the u3² number, which can't decide (and, from the second version, the lines on wave (0,1,1), which couldn't either); "u1 follows"; "S is a case of T"; and "their log confirms f, not 2 f" (it computes X from R, so it can't).
**Choices:** one streak wave; sorting X22 into g, l and b, which is a way of reading and not a measurement; the lean of an older net; the forgetting; the line in section 5, set by the size of the miss. No repair is proposed.
