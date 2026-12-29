# Form C: can the medium be made of smaller relatives of the same eddy? (Ealhswith, 29 December 2026)
**Status:** author's word, waits for a judge. Paper only. Asked by Ada: form C of card [4A](seeds/4A/card.md), with the medium made by smaller relatives of the same eddy, shares included, nothing put in; judged before any run.

## 1. The form, written out
Constant stress u*², density 1, far from viscosity. Mean U' = u*/(kappa y). An eddy of size H stands on the wall. Its relatives are the same motion stretched, H' instead of H, speeds unchanged. In the plane average the eddy carries the stress u*² g(y/H), g >= 0, falling fast for y > H.
Relatives of all sizes stand on the wall with n of them per unit of ln H'. The stress must be even:

    n * integral of g(s) d(ln s) = 1        ->  n is an output, no share is put in.

The medium of eddy H is made by the relatives smaller than b H. Their share of the stress at height y, and the viscosity it makes if they answer the mean shear there as a viscosity does:

    M(y/(b H)) = n * integral over s > y/(b H) of g(s) d(ln s),       nu_e = kappa u* y M(y/(b H)).

M runs from 1 at the wall to 0 far above b H. This replaces the free choice between C' and C''. Left: b, the border; a scalar answer; existence as the rule for kappa.

## 2. First obstacle: the energy has nowhere to go
The mean flow gives u*² U' per height. Each eddy hands nu_e 2 s:s to its medium, that is to its smaller relatives, who hand it on. All of them are stretched copies. Copies turn into heat only nu * (fixed number) u*²/y², which vanishes against u*³/(kappa y) as y+ grows.
This is the judged result of [page.md](page.md), section 3: under constant stress a stack of exact stretched copies with repeating averages carries no speed gain. So U' = u*/(kappa y) with finite kappa and "all motion is relatives" contradict each other. **Relatives alone can't be the medium, for any b, any shares, steady or not.** The equations of section 1 hide this, because nobody asks the medium where it puts what it is given.

## 3. Second obstacle: no largest slope
A relative smaller than H doesn't reach up to y > H. So above b H the medium of eddy H is empty, M -> 0, while the shear is still there. For motion at heights around Y the balance of gain against drain is

    integral of (-uv/y)  over  integral of (y M 2 s:s)   ~   1 / M(Y/(b H)),   without limit as Y grows.

Energy then sets no ceiling on kappa: the 0.6243 of form C' (and of D78) rested on a viscosity that grows for ever. That isn't a proof that eddies exist at any kappa. It says that nothing known holds the largest one down, and what would hold it down, larger relatives, isn't in the medium by its definition.

## 4. The border
**Line, fixed now, before any number:** if kappa moves by more than **10%** when b is doubled or halved, the border is an input and the form is out. (10% is the examiner's line for every other switch of form C, `seeds/lines/lines_4A.md`; the benchmark asks for less.)
On paper I expect it to fail: at height y about H the medium is made only by relatives between y and b H, that is of the eddy's own size. There is no gap in size for the border to lie in. *Example with a made-up shape,* g proportional to s exp(-s), so M = exp(-y/(b H)): at y = H/2 the medium is 0.37, 0.61, 0.78 of its full strength for b = 1/2, 1, 2.

## 5. What would get past the first obstacle
The medium must hold motion ever finer than y at height y, and such motion doesn't stand on the wall. It isn't a stretched copy of the eddy; it lives in the eddy's own strain, far from the wall. Then nu_e = a u* y with a number a that this second kind of motion must supply. That is the old unknown again, though in a cleaner setting: strain that is nearly even over the fine motion, and no wall.
So the form becomes: one eddy on the wall, solved exactly; fine motion off the wall in even strain, with an answer that may be more than a scalar. I know of no derivation of a.

## 6. If the judge upholds this
Form C with relatives as its medium stops here, without a run. I'd put to Ada: either form C waits for a number a (and a tensor form) derived by a version that works on motion in even strain, or version 3 takes up that second kind of motion itself.
