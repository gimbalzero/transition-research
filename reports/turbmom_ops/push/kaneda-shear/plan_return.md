# How much does the longest streak get back in the exact flow? (plan, Ermengild, 29 December 2026; for a judge; nothing has been run)
**Why.** On the stirred flow at shear 1 (page 3f) the form keeps too much u2 in the streak k = (0,0,1), pairs too little. Page 3g sorts each closure's balance of u2² into gain, loss (with the streak's own C22) and return (with C21: the streak's u1 bends smaller waves, and they feed u2). Return over R22: form .25, pairs .13. Only the exact flow can say which is nearer (Ealhswith's candidate, `push/v3-motion/streak_miss_22.md`).
**Known to me when writing:** all closure numbers of 3g; the draws' averages R; no return of the exact flow, in any form.

## 1. What is measured
Flow of R5: net 17.5, shear 1, stirring .03, viscosity .10, exact cut equations. s(t) is the streak's amplitude, u' all other waves. Exactly:

    X22 = 2 Re < s2* N2(u',u') >          N2: the exchange term of the streak's u2 equation

In a window [t0, t] follow beside each draw two more fields, j = 1, 2, on all waves but the streak:

    dw_j/dt = L w_j + 2 N(u', w_j) + M(s) w_j + M(s_j e_j) u' ,     w_j(t0) = 0

M(s) u' is the exchange of the streak with the other waves, both orders; s_j e_j is its j-th component alone. A wave that comes in or leaves does so for w_j as for u'. In words: w_j is the change of the smaller waves if the push they get from the streak's u_j is raised by a small fraction, from t0 on, the streak itself held as it was. With the look-back age a = t - t0:

    return(a) = 2 Re < s2* 2 N2(u', w_1) > ,    loss(a) = - 2 Re < s2* 2 N2(u', w_2) > ,    gain(a) = X22 + loss(a) - return(a)

**The closures are read the same way:** the same sums of page 3g with the memory integral over the last a only, from the settled state; gain again as what is left.
**The parts add up by definition;** so X22 is printed twice, from the trios and as 2 nu K² R22 - f, and must agree within 3 standard errors.

## 2. Is there a sharp answer? (fixed now)
Ages a = .5, 1, 1.5, ... to 6. Rates: return / R22 and loss / R22. The two closures differ by .12 in the return's rate; a quarter of that, **.03**, is the size that matters.
*Settled at age a\\*:* the smallest a from which both rates, at all later ages up to a* + 2, stay within .03 of their value at a*, **and** three standard errors are under .03 at each of these ages. The value is the one at a*.
*No such a\\* up to 6:* **"the exact return has no sharp meaning on this flow."** That is a full result: nobody argues from the return again, for or against any form.
The closures' own settling is printed beside; each is taken at the same a*.

## 3. Known answers, before any run on the flow
1. *Weak imposed streak:* s given and steady, small; u' stirred, no exchange among themselves. Then second order is exact: the parts equal the integral of linear answers, done by separate quadrature. Pass: within 3 standard errors, those under 2%; and the parts fall as the streak's square.
2. *w is the derivative it claims to be:* two copies of one draw, the push of s_1 raised by 1e-4 in one from t0; difference over 1e-4 against w_1 at a = 2. Pass: 1e-3 of w.
3. *The flow is untouched:* averages as in R5's draws, within 3 errors.
4. *Closures:* at the largest age their parts equal page 3g's.

## 4. Runs
Step .05, start .02, settling to t = 16 (steady there: gate of R5), then windows of 6 one after the other to t = 40, in each the fields start anew. 2000 draws; if three errors are over .03 at a = 3, once more with 20000. *Beside:* step .025 with 500 draws of the same seeds and stirring; net 26.5 isn't run. Cost: 12 core minutes, up to 2 hours.
Step error: the change of the rates at a* must be under .03, else "not resolved", no word.

## 5. Outcomes
r = the exact return rate at a*, e = 3 standard errors + step change.
| Outcome | Word | What we do |
|---|---|---|
| Not settled | "no sharp meaning" | the return is dropped as an argument; the streak's miss needs another idea |
| r within e + .03 of the form's, not of pairs' | "the form's return is about right; the candidate isn't borne out" | look at gain and loss, which are then too small in the form |
| r within e + .03 of pairs', not of the form's | "the form gives back too much; the candidate has support" | by hand: what makes C21 and the bent waves' answer last too long together |
| Within of both (possible only if e is large) | "can't tell" | nothing |
| Between them, or outside, and near neither | "both returns are off", with sizes and sides | the candidate has support only if r is below the form's; said so |

The loss and the gain are printed with the same ages and errors, beside, without a word: the three parts of one closure can be off together and cancel.

## 6. What it can't show
- *Cause.* A right or wrong return doesn't say why. More lean gives more return and the other way round; all three states (draws, form, pairs) have their own lean, -1.77, -2.04, -1.66. So the rate per R22 is also given **divided by the lean**, beside.
- w_j is a small-change answer about the exact flow; the closures' memory is an average answer. For large pushes the two needn't be alike.
- One wave, one flow at low speed, one net.
**Choices, none forced by an equation:** holding the streak while its push is raised; both orders of the exchange in w; which waves count as "smaller" (all others); ages and .03; windows from a common start. No result enters any form.
