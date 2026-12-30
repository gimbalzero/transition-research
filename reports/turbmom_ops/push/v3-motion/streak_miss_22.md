# Version 2.2's miss in the longest streak: a second hand (Ealhswith, 29 December 2026)
**Status:** paper, one small geometry calculation, no run of any form. **Judged: SOUND WITH LIMITS as a candidate only; the drain sums of section 3 were UNSOUND as printed** ([report](../../judge/v3_streak_miss_22_derivation.md)). The sums are redone and the judge's nine sentences changed since; the changes themselves are unjudged. **My first answer is withdrawn.** It was pushed (42f65fd2c) before I read section 3f on `claude/kaneda-shear` (838669fd1); Tetta then found that it left out the streak's own u1, and a wrong sign. This page is the second answer, written *after* reading 3f and 3b, so it isn't blind. 3f gives no cause; 3b has a guess (S below).
**In short:** a candidate, not a finding. The drain of the streak's u2 by smaller waves runs partly backwards: the streak's u1 bends those waves too, and they feed u2. That part grows with memory and with the streak's lean. **Since measured in the exact flow (section 7): too large in the form, not seen to be off in pairs, and a third of the form's fault at most.** *Not shown:* that it causes the miss, or why tilted waves are spared. I found no number in the existing runs that tells it from its main rival.

## 1. The exact balance
Shear U = S x2 e1, wave k = (0,0,K), viscosity nu, stirring f; p + q = k, so p1 = -q1. Here u3 = 0, and pressure acts on u3 only:

    0 = f - 2 nu K² R22 + X22,        X22 = 2 K sum_p Im < u2(k)* u3(p) u2(q) >

- **S stands in no term**, for k = (0,k2,k3) neither in the balance of the whole cross-shear motion (u2,u3).
- **X22 is no evidence of its own.** Settled (averages over whole periods), X22 = 2 nu K² R22 - f whatever the closure: "drained too slowly" and "u2² too large" are one statement.
- Shear reaches R22 by two ways: through the partners, and through the streak's own u1, which S makes from u2 (lift-up, so R12 < 0).

## 2. The two closures beside it, term by term
| Term of X22 | Exact | Form (Kaneda's step, shear in full) | Pairs |
|---|---|---|---|
| **gain** g: partners beat into the streak | K² sum C33(p) C22(q) + C32(p) C23(q), kept while the streak remembers, plus ties | the same products with C = G R, on paths | the same with its own C |
| **loss** l R22: the streak's u2 makes a ripple in q, p carries it back | C22(k), C(p), answer of q, plus ties | the same, memories multiplied | the same with its own |
| **return** b R22: the streak's *u1* makes a ripple in q, the ripple has u2 of its own, and pressure and shear make more, p carries it back | C21(k), C(p), answer of q, plus ties | the same | the same with its own |
| the three forgetting *together*; bending beyond second order | in the ties | left out | left out |
| being carried along | cancels among the three | taken out by reading on paths | counted as forgetting |

**R22 = (f + g) / (2 nu K² + l - b).** If only the bottom is at fault, the form's u2² (1.25 of the draws') has it one fifth too small, the pairs' (.89) one eighth too large. The averages can't say whether g is at fault instead. And g may hold a piece of the same kind as b: the streak's own answer can turn u1 into u2 through its loss (not looked at).

## 3. The candidate: the return (L)
**What geometry says** (`streak_22/kernel_both.py`). A weak gradient of the streak acts for a moment on waves much smaller than it; shear, pressure and turning in full, no loss. K22 is the later drain of u2 by du2/dx3, K21 by du1/dx3 (round start; for waves sheared beforehand K21 begins above zero):

| S x age | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| K22 | .27 | .24 | .19 | .16 | .14 |
| K21 | 0 | .21 | .32 | .36 | .36 |

With a forgetting exp(-age/m) **put in by hand** and a lean R12/R22 = -1.39 (the draws' on an older net), the integral of [K22 + (R12/R22) K21] exp(-age/m) over ages 0 to 16 is (`streak_22/kernel_drain.py`; double the age step changes at most .0001, stopping at 8 at most .003; the judge's own code agrees):

| waves sheared beforehand by | S m = .15 | .3 | .6 | 1 | 1.5 |
|---|---|---|---|---|---|
| 0 | .033 | .051 | .052 | .005 | -.098 |
| 0.5 | .008 | .006 | -.021 | -.087 | -.196 |
| 1 | -.019 | -.042 | -.098 | -.185 | -.308 |
| *without lean: 0 / 1* | *.040 / .030* | *.078 / .061* | *.150 / .120* | *.236 / .190* | *.329 / .259* |

So in this limit l and b are of one size, and the net drain can fall with memory where l alone rises (over these memories). *When it falls depends on the waves' past:* from the shortest memory on for waves sheared by 1 beforehand, from .15 on for 0.5; for a round start it rises to .3, is flat to .6 and falls after that.
**It could fit both signs:** too long a memory in the form, too short in pairs, which count carrying as forgetting. *Neither is shown.* A very weak hint for the form: with its own rule C = G R, a real motion would need R(t) - G R(s) G^T >= 0; at the worst wave and age it is short of that by 3% of the total energy (last column of its R5 logs). Which wave isn't logged, and pairs' logs have no such column.
**And it feeds itself:** more u2, more u1; if u1 grows faster than u2, more lean, more return.
**Why the streak and not tilted waves: my reading, not shown.** A tilted wave has terms with S of its own (pressure, turning), which may hold its level, and it leaves the net after a few 1/S. A wave with k1 = 0 stays, and its u2 has only stirring, viscosity and exchange. Among those the longest has the weakest viscosity and, on the older nets, the strongest lean.
**Limits.** The real partners are about the streak's size, not much smaller; forgetting is by hand; one lean and one strength of the streak at all past ages; one wave strength for all directions. (Beyond age 4 the kernels themselves need more directions; the sums don't feel it.) The table shows a sign and a size that are possible, not the form's own.
**A second fault that L can't explain:** on the older nets 3b finds wave (0,1,0) too large in u1² with too slow a loss, and that wave has no u2 at all.

## 4. The rivals
| | Says | For | Against |
|---|---|---|---|
| **L** (section 3) | the return is too large in the form, too small in pairs | can have both signs | size and memory in both closures unknown; (0,1,1) shows no excess on the older nets; (0,1,0) is outside it |
| **S** (Ermengild, 3b) | a strong slow streak is itself a main flow for the waves on it; the closure has it to second order only | the miss rises with the streak (and with shear, so this can't be told apart) | pairs share this lack and miss the other way; weak, since L too needs two opposite errors |
| **T** (mine, first page) | partners share their forgetting; closures multiply it, so l is too small | makes the form's l smaller than the true one, so u2² too large; what it does to b wasn't looked at | pairs share it too; needs a motion larger than the partners to carry them alike; on this net only the streak and its like could be that |
| **P** (mine) | partners' u3 is wrong | nothing | summed over all waves with k1 not 0 the energy is right on the older nets (1.02, .99 at shear 1; stress 1.05, .96); no wave's u3 was read |

L and S don't exclude each other.

## 5. The one number
**I found none in the existing runs that tells L from S.** The runs' output files hold the strengths R wave by wave, not the memory, and the streak's lean and strength rise together with shear. (That R5's files still exist I haven't checked; they aren't committed.)
**The nearest one doesn't decide:** the form's u2² of wave (0,1,1) over the draws', a slow wave with less lean than the streak. L expects some excess, S has no figure for it, and the wave isn't a clean control: its gradient points partly along x2, so its l and b differ from the streak's. On the older nets it is .98 and .93 at shear 1, beside 1.13 and 1.24 for the streak (the form's lean -.9 and -1.0 beside -1.6 and -1.8). Their edge reading was later found wrong.
**A number that tests one part of L, not L against S:** the form's own b over (2 nu K² + l - b) at (0,0,1), g and l and b summed apart. *Below 1/4:* taking b away, with l and g kept, doesn't bring the form's u2² down to the draws'. So too large a b alone isn't the cause. A memory that is wrong in l and b together would not be refuted by that. *Above 1/4:* the return is large enough, no more. It isn't in any log; the sums would have to be evaluated again on a settled state, which is for Ada and Ermengild to decide.

## 6. Added after the judge: the parts, printed by Ermengild (43f70a795, `push/kaneda-shear/page.md` 3g; one hand, unjudged)
Settled R5, wave (0,0,1), stirring .03, 2 nu K² = .2:
| | R22 | gain g | loss l | return b | b over the bottom |
|---|---|---|---|---|---|
| Form (A) | .138 | .0166 | .38 | .25 | **.73** |
| Pairs | .098 | .0225 | .46 | .13 | .24 |
| Draws | .110 | - | - | - | - |

- **Above my line of 1/4: the return is large enough to make the form's miss. No more than that.** It is about twice as strong in the form as in pairs; about a third of that goes with the form's larger lean, the rest with how the partners answer. *Against "too long a memory" as the whole story:* the form's loss is a fifth weaker than pairs', and by section 3 a longer memory alone would make it stronger (Ermengild).
- *My arithmetic:* change one part only, the others kept, until R22 is the draws'. Return: .16 from the form, .19 from pairs. Loss: .47 and .40. Gain: .007 and .029. So a wrong gain alone would need opposite values in the two closures; between return and loss this doesn't decide, and the two closures differ in every part at once.
- The draws give no parts, so which part is wrong stays open. Lean and return feed each other: which came first can't be said.

## 7. The flow's own parts (Ermengild, 400e52c, `push/kaneda-shear/page.md` 3h; the return AUDITED, upheld with limits; loss and gain without a word)
Exact flow of R5, looking back 2 units, all over R22:
| | gain | loss l | return b | l - b |
|---|---|---|---|---|
| Flow | .39 | .60 | **.14** (e = .013) | .46 |
| Form | .12 | .38 | **.25** | .14 |
| Pairs | .22 | .45 | **.13** | .32 |

- **Half of the candidate stands:** the form's return is too large. **The other half isn't borne out:** pairs' return isn't seen to be too small. So one fault, the return, doesn't explain both misses.
- **It isn't the main part of the form's fault either.** Of what l - b lacks in the form (.32), the return makes a third (.11), the loss itself two thirds (.21). Both closures lose too little *and* gain too little; errors on both sides partly cancel, and more so in pairs. Pairs' better total is therefore no sign of a right balance.
- *Section 6 is overtaken:* there I changed one part at a time and called a wrong gain alone unlikely. All parts are wrong at once, so such sums say nothing about the cause.
- *A number, no finding:* up to a look-back of 1 the form's return is the flow's (.241 and .240); after that the flow takes part of it back and the form doesn't. Only age 2 carries a word by the plan.
- *Not shown:* why loss and gain are too small in both. Second order in the partners and a single Gaussian source are what they share.

**Withdrawn from the first page:** "old ages don't hand motion back" (true of K22 alone); "not one memory too long or too short"; "the shear reaches R22 only through the partners"; the sign in the gain; the u3² number, which can't decide (and, from the second version, the lines on wave (0,1,1), which couldn't either); "u1 follows"; "S is a case of T"; and "their log confirms f, not 2 f" (it computes X from R, so it can't).
**Choices:** one streak wave; sorting X22 into g, l and b, which is a way of reading and not a measurement; the lean of an older net; the forgetting; the age step and the last age; the line in section 5, set by the size of the miss. No repair is proposed.
