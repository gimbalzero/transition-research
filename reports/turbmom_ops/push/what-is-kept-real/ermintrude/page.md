# The swirls that gave a kick know it (Ermintrude, 1 January 2027; one hand, unjudged, screen-grade)
**JUDGED: sound with limits** ([report](../../../judge/push_who_pays_derivation.md), Bertrada). Holds for swirls that don't act on each other; for others the average has no closed form, which isn't a fault of principle. It doesn't keep equal sharing of energy with few partners.

## Plain words
A hard kick comes from lively swirls. So do not add the kick to U as a separate force and then ask swirls who never heard of it to pay.
Put the kick INTO the swirls: average only those swirls that would have given this push, and let U feel nothing but them.
Then there is one account, and it closes. It works cleanly for swirls with no life of their own. For swirls that forget and are reborn it is NOT done.

## The rule (smallest flow, N pairs on one U)
Truth: U' = N^-1/2 sum x_i conj(y_i),  x_i' = -U y_i/(2 sqrt N),  y_i' = -conj(U) x_i/(2 sqrt N);  E|x|^2 = E|y|^2 = 1, round Gaussian.
Kick: q = sum x_i conj(y_i) of the untouched swirls (p = q/sqrt N is the push U would get with no response). Draw q from its exact law.
Swirls given the kick: C = [[m, q/N],[conj q/N, m]],   m(q) = E(|x_i|^2 | q).   Then, with no further randomness,
    U' = sqrt N C12,     C' = A C + C A,     A = -(1/(2 sqrt N)) [[0, U],[conj U, 0]].
    complex:  m = |q| K_N(2|q|) / (N K_N-1(2|q|));     real:  m = |q| K_(N+1)/2(|q|) / (N K_(N-1)/2(|q|))     (checked against draws at N=1)
Real trio written out, S = integral of U:   S'' = p cosh S - m(p) sinh S.   (Truth: the same with m replaced by this copy's (x^2+y^2)/2.)

## Shown by hand
- Energy, copy by copy of the rule: d/dt |U|^2/2 = Re(conj U C12) sqrt N = -d/dt [N tr C/2]. Its average over q is N exactly (tower rule), as in the truth.
- No negative squares: C starts as a true conditional moment (so |q|/N <= m) and C(t) = M C M^dagger.
- No spring from the origin: (U, q) -> (e^i a U, e^i a q) maps solutions to solutions with the same weight (m depends on |q| only; checked, 3e-16).
  This is symmetry of the law only. A nudge of U alone does move U against the swirls' memory, as in the truth. A held pattern that slides
  was NOT tested: this flow has none.
- No number put in. The start's variances are data of the start.
- Large N at fixed U: m -> 1, q/sqrt N Gaussian, U' = p - integral U (1 + O(1/N)). For swirls with no life of their own that is pairs (random coupling) exactly.
- Small times (real N=1, U(0)=0): U^2 = p^2 t^2 - h p^2 t^4/3 + p^2 (8h^2 + 9p^2) t^6/180. Since E(p^2 h) = E(p^2 m), the rule is right through t^4;
  the first error, at t^6, is the spread of h at given kick. Kick added to kick-blind swirls is wrong at t^4 (E p^2 h = 3, E p^2 E h = 1).

## Why a separate kick cannot work (proof, elementary)
Suppose U' = F[U] + f, F causal from pairs and bounded while U is, f Gaussian, its law not depending on the copy's swirl energy, and each copy obeys
|U|^2/2 + e = E with e >= 0 and E bounded. Then |U| <= sqrt(2E), so |integral of f over [0,T]| <= 2 sqrt(2E) + T max|F|. A nonzero Gaussian breaks any bound
with positive probability. So the copy's energy must be drawn TOGETHER with the kick. (Booking e = E - |U|^2/2 "closes" any rule and means nothing unless e >= 0.)
Numbers, real N=1, F = -sinh S: booked e < 0 in 9% of copies at t=1, 6% at t=8; lowest -5.4.  This does not cover kicks whose law depends on the copy's energy.

## Against draws of the same few equations (<|U|^2>; 60,000 draws, error about .005; "rule" = given the total kick q)
| start, kind, N | t=.5 | t=1 | t=2 | t=8 |
| U=0, real, 1: truth / rule | .200/.199 | .473/.460 | .517/.266 | .403/.282 |
| U=0, complex, 1 | .211/.215 | .577/.582 | .806/.653 | .561/.430 |
| U=0, complex, 3 | .223/.224 | .656/.655 | .819/.713 | .512/.608 |
| U Gaussian (truth stays 1), real, 1 | .996 at .5 | .900 | .568 | .839 |
| U Gaussian, complex, 8 | .999 | .988 | .919 | .875 |
Large N, complex, U=0, t=8, truth / rule / each-pair form:  N=8 .571/.817/.621;  32 .807/.955/.832;  128 .922/.972/.933  (error .007; 20,000 draws).
So: good to t about 1; at later times off by up to .25 (U=0) and .45 (round start, which the rule does not keep); the gap falls with N.
Pairs keeps the round start at 1 exactly (recalled, not run here): there pairs is better than this rule.

## Where it breaks
1. The condition is incomplete on purpose. U's own path tells more: U' = p cosh S - h sinh S reveals h. "Given kick AND path" is the truth with nothing averaged
   (reading A of the judge). The rule conditions on the kick only, never updates, and so drifts from the round state.
2. WHICH kick. Equal frequencies: U receives only the total, q. Distinct frequencies: the kick's history names every q_i, so "given the history" means
   each pair on its own q_i (m at N=1, q_i). The two differ at small N (table: each-pair is closer) and agree as N grows. One sentence, "given the whole
   untouched push U would receive", covers both, but its jump between them is ugly and nothing but that sentence forces it.
3. Living swirls (the real closure: swirls damped and renewed by others). The kick is then a new random push at every time, and drawing swirls "given it"
   needs them redrawn. By hand, not run: redraw (C, q) from the start law and the swirls get back the energy they had paid, which is the old hole again.
   Redraw at the pool's CURRENT level theta and copy-by-copy energy is lost at each redraw; on average theta is "energy left", an average whose condition
   (what is known at redraw time) I cannot write without choosing it. Rate and law of redraws: nothing forces them. NOT SOLVED.
   Conditioning on a whole kick path of a living swirl field has no closed form that I know.
4. Several long waves on the same swirls: conditional moments given several q_k have no closed form; only the large-N form (next) extends.

## Forms tried (6)
A  mean brake from kick-blind swirls + drawn kick: negative swirl energy (above). The charter's own gap.
L  swirls given the kick by straight-line regression, [[1,p],[p,1]]: impossible state for |p|>1 (32% real, 37% complex), U runs away (18% of copies by t=3).
T  exact conditional on the total kick: the rule above.
E  exact conditional pair by pair: closer to truth, but conditions on more than U receives when frequencies are equal.
M  least-informed Gaussian with C12 = q/N: m = (1 + sqrt(1 + 4|q/N|^2))/2, no Bessel functions, extends to several waves, T's large-N limit. Worse at small N
   (.16 against .27 at t=2, truth .52), and its swirls average N+1 units of energy where the truth has N: same order as U's energy. Not preferred.
R  redraws for living swirls: on paper only, fails or needs choices (break 3).

## Assumed / choices, and what forces them
| choice | what forces it |
| swirls known only through the kick they gave | nothing; this IS the physical claim |
| what "the kick" is (total or each) | what U receives; see break 2 |
| exact conditional moments, second moments only carried | the start law and linearity of swirls at given U; round Gaussian start is the case's data |
| condition set at the start, never renewed | nothing; right only for swirls with no life of their own |
| real flow (swirls not born round or Gaussian) | nothing written; the conditional needs the joint law, pairs give two moments only |

## What would kill it
Rule: a held, forced pattern where it puts a spring on sliding; or a living-swirl version that cannot keep energy without a chosen rate.
Core: a proof that no state of the swirls drawn with the kick can keep energy once the kick changes in time.

## Open
Living swirls; walls and shear (C(0) then is pairs' covariance, conditional not closed); several waves; surprising prediction for a flow: none yet.
Files: kick.py (rules and truth), t1.py (tables), t2.py (N, forms A and L, symmetry, m), t3.py (large N, step halving: same to 5 digits), t4.py (series).
