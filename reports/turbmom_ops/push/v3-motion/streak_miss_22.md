# Version 2.2's miss in the longest streak: a second hand (Ealhswith, 29 December 2026)
**Status:** paper, one small geometry calculation, no run of any form. Unjudged. **My first answer is withdrawn.** It was pushed (42f65fd2c) before I read section 3f on `claude/kaneda-shear` (838669fd1); Tetta then found that it left out the streak's own u1, and a wrong sign. This page is the second answer, written *after* reading 3f and 3b, so it isn't blind. 3f gives no cause; 3b has a guess (S below).
**In short:** the likeliest place is the drain of the streak's u2 by smaller waves. Part of it runs backwards: the streak's u1 bends those waves too, and they feed u2. That part grows with memory and with the streak's lean. *Not shown* to be the cause.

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

**R22 = (f + g) / (2 nu K² + l - b).** If only the bottom is at fault, the form's u2² (1.25 of the draws') has it one fifth too small, the pairs' (.89) one eighth too large. The averages can't say whether g is at fault instead.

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

So l and b are of one size here, and their difference moves by more than either. For memories of one turn of the shear or so, **a longer memory lowers the net drain, a shorter one raises it.** Without the lean it is the other way round.
**It could fit both signs:** too long a memory in the form, too short in pairs, which count carrying as forgetting. *Neither is shown.* A hint for the form: its answers break the bound R(t) - G R G^T >= 0, which every true pair of memory and strength obeys, by 3% of the energy (last column of its R5 logs). At which wave isn't logged.
**And it feeds itself:** more u2, more u1; if u1 grows faster than u2, more lean, more return.
**Why the streak and not tilted waves.** A tilted wave has terms with S of its own (pressure, turning), which hold its level, and it leaves the net after a few 1/S. A wave with k1 = 0 stays, and its u2 has only stirring, viscosity and exchange. Among those the longest has the weakest viscosity and, on the older nets, the strongest lean.
**Limits.** The real partners are about the streak's size, not much smaller; forgetting is by hand; one wave strength for all directions. The table shows a sign and a size that are possible, not the form's own.

## 4. The rivals
| | Says | For | Against |
|---|---|---|---|
| **S** (Ermengild, 3b) | a strong slow streak is itself a main flow for the waves on it; the closure has it to second order only | the miss rises with the streak | pairs share this lack and miss the other way |
| **T** (mine, first page) | partners share their forgetting; closures multiply it, so l is too small | would lower l in the form | pairs share it too; needs a motion larger than the streak, and there is none on this net |
| **P** (mine) | partners' u3 is wrong | nothing | all waves with k1 not 0 hold the right energy on the older nets (1.02, .99); their u3 alone wasn't read |

L and S don't exclude each other.

## 5. The one number
**The form's u2² of wave (0,1,1) over the draws', in R5's saved states** (net 17.5, t 20 to 30). It is slow like the streak, has the streak as a larger motion beside it, and leans less.

| Result | Then |
|---|---|
| 1.05 or less | against T: a slow wave with a larger motion beside it isn't too strong. L stays |
| 1.25 or more | against L as the lone cause: as much excess with less lean |
| between | no word: L expects some excess there too |

*Not blind:* on the older nets, whose edge reading was later found wrong, it is .98 and .93 at shear 1, beside 1.13 and 1.24 for the streak; lean -.9 and -1.0 beside -1.6 and -1.8.
**It doesn't part L from S, and I found no number in the existing runs that does.** Lean and strength of the streak rise together with shear, and the runs save R only, not its memory. What would do it is b beside l at (0,0,1), from the form's own sums: if b is less than a quarter of (2 nu K² + l - b), then even no return at all wouldn't repair the form's u2² with g as it is, and L alone is refuted. That needs the sums evaluated again, which is Ada's and Ermengild's to decide.

**Withdrawn from the first page:** "old ages don't hand motion back" (true of K22 alone); "not one memory too long or too short"; "the shear reaches R22 only through the partners"; the sign in the gain; the u3² number, which can't decide; "u1 follows"; "S is a case of T"; and "their log confirms f, not 2 f" (it computes X from R, so it can't).
**Choices:** one streak wave; sorting X22 into g, l and b, which is a way of reading and not a measurement; the lean of an older net; the forgetting; the lines in section 5, set by the size of the miss. No repair is proposed.
