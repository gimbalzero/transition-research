# From the other end: what strong exchange demands (Friedrun, 28 December 2026)
**JUDGED (Theudelinde, [report](../../judge/push_strong_side_derivation.md), whose wordings bind): UNSOUND in its main claim. The counterexample (6) breaks two exact demands: a turned basis with copies, and unstirred or slaved swirls. So "at least one function stays free" isn't shown, nor that this route can't work; neither is refuted. (1) to (5) are sound with limits; "unstirred shear turbulence has no strong limit" is overstated.**
Read at bc7b401f. **HINT: one hand, screen-grade, made-up nets, unjudged.** Nothing measured or fitted. [H] by hand.

## In six lines
1. **Still free, by at least one function of one variable.** All demands together don't fix how foursomes disturb a trio. No form comes out.
2. On a finite net that mixes, the strong end is known exactly: equal energies, with a response fixed by undisturbed motion.
3. A flow fed only by a mean gradient never gets there. Its exchange strength is no knob; it settles between the known ends.
4. "Don't depend on where we stop" is an identity of the ladder. By itself it selects nothing.
5. With sizes far apart it excludes: form B fails without bound beside small fast swirls, four single losses fail under a slow large one.
6. Yardstick for any closure: its response at equal energies.

## 1. The demands
du/dt = L u + c n(u) + white stirring 2Q; n_i = sum over trios of A_ti u_j u_k, sum_i A_ti = 0. T = <u_i u_j u_k>, S = R3 b.

| demand | status |
|---|---|
| **Amplitude:** T(l² R; l L) = l³ T(R; L). Without friction, degree 3/2 times a pure function of shapes | exact |
| **Arrow:** reversed frictionless motion has the same R and -T. R alone can't give T's sign; vanishing friction or a start as strangers must | exact |
| **Order:** settled, sum b^H T = -tr L (c = 1) | judged; the pair balance summed |
| **Equal energies** exchange nothing; near them (3) | exact if the net mixes and keeps energy alone |
| **Uniform ride** drops out; slow ride only for neighbouring trios together | judged |
| **Side by side, relabelling, basis, copies, empty motion** | exact; they fix how T is written, not its size |
| **Constant hand-over** | exact with friction only at tiny sizes; that carrying swirls don't feel friction is a physical claim |

**Strong end of a finite net.** Losses d, stirring q, th = sum q/sum d, a_i = d_i - q_i/th. As c grows:

    density -> Gaussian with all energies th                                              (1)
    c <u_i n_i> = th a_i,    sum a_i = 0                                                  (2)
    R_i - th = -(1/(c th)) sum_j X_ij a_j + s/c,   X_ij = int_0^inf <e_i(s) e_j(0)> ds    (3)

e_i = u_i² less its mean on the energy shell, moved by n alone. One s for all, from sum d_i R_i = sum q_i. X is symmetric, never negative. This is a fluctuation relation (Green-Kubo), long known.
*Check* (`equal.py`, five swirls, ten trios), c (R_i - 1):

| | |
|---|---|
| net 1, (3) | 1.78, -.76, 1.54, 2.05, -1.25 |
| net 1, draws, c = 32 (+-.04 to .07) | 1.73, -.73, 1.41, 1.85, -1.10 |
| net 2, (3) | 6.29, .09, 1.95, 1.98, -3.26 |
| net 2, draws, c = 32 | 5.06, -.22, 1.41, 1.21, -1.96 |

Net 1 closes in. **Net 2: undecided.** It moves the right way from c = 8 to 32 but isn't there, and one entry of X still grows at age 40.

**A lone trio is different;** it keeps two quantities. From c = 32 to 128, S stays (.056, .055) while T/S falls from .057 to .014 (`onetrio.py`). A rule T = Theta S with Theta > 0 made only of R's shapes is wrong there. Energies hide it: they differ by at most 3% from those with S = 0.

**Two strong ends** [H]. (a) Finite net, losses and stirring slow against exchange: equal energies, T -> 0. (b) A cascade: unequal at every size, endlessly many swirls. Small nets with growing c go to (a), never to (b).
With a fixed mean flow and no stirring, u -> u/c removes c altogether: R scales as 1/c², nothing else changes. **Unstirred shear turbulence therefore has no strong limit to build from.**

## 2. Where we stop looking
Settled, the ladder is linear at given R: A C = s, C all products of swirls. Split it into kept (K) and removed (r):

    A_eff = A_KK - A_Kr A_rr^-1 A_rK,     A_eff C_K = s_K - A_Kr A_rr^-1 s_r              (4)

One go or one by one gives the same (Schur complements).

- **The demand is met identically** by the exact law, by any ladder cut anywhere, and by every closure that adds up trios, if "mean effect" is whatever the rule itself gives.
- **As an equation:** F(net; A) = F(net less r; A_eff). Writing A_eff on a trio needs the life of the foursomes that contain r. The gap is moved, not filled.

**It bites only if what is left out may do nothing but something simple:**

*Small and fast.* With forgetting time tau far below the kept trio's, they give each kept swirl its own loss and a force. A trio loses the sum of three, a foursome of four. For one trio disturbed with strength f:

    exact: rate = f tau;     form B: rate = sqrt f;     B/exact = 1/(tau sqrt f) -> infinity   (5)

There B forgets too fast and hands over too little. It has the same root as the judged weak-limit miss; I add that it has no bound. It doesn't explain B's stress on real waves, which was too high.

*Large and slow.* The closed trio loses nothing, while each leg alone loses about k²V²tau. A sum of three positive losses can't vanish.

**So "what is left out acts on swirls one at a time" is right downwards in size and wrong upwards.** Demanding it for every split contradicts the slow ride. Legs fails upwards, B downwards.

**Known to fail in print.**
- Forster, Nelson, Stephen (from memory): right at the largest scales, because exchange dies out there.
- Yakhot, Orszag (partly from memory): stirring exponent carried from 0 to 4, new higher terms dropped, sizes taken far apart. Eyink: such terms don't fade, whatever the exponent. Avellaneda and Majda: right in one regime only of a solvable model.
- Functional renormalisation: exact flow equation, not closed; one chooses a cutoff shape and a set of terms. At large wavenumbers the ride closes it for times apart. That fixes carrying, not hand-over.

## 3. How much is left
**Statement** [H]. Let T be the exact settled averages as a function of R and L. For each trio put

    x_t = m_t |T_t|² / (R_k R_p R_q),     T^g_t = T_t (1 + g(x_t)),   g(0) = 0, 1 + g > 0  (6)

m_t = 1 on a net; in a continuum, the number of waves in a cube as large as the trio. T^g keeps:
- *amplitude, arrow:* x has degree zero and is even;
- *energy:* one factor per trio;
- *weak end:* x ~ c², so g ~ x^n changes nothing below relative order c^2n;
- *equal energies:* T is linear in the departure, x quadratic, so (3) stands;
- *stopping:* x_t uses only the trio's own numbers, which (4) leaves alone;
- *side by side, relabelling, ride:* x_t belongs to one trio and is smooth across neighbours (slow ride: in the limit of a very large rider);
- *constant hand-over:* x_t is the same at every size; only the constant changes, by (1+g)^(-2/3);
- *order:* the settled balance, which T^g's own R obeys. For small g its energies stay positive, unless the old solution sits at a fold.

*Limits:* possible R while marching isn't shown; between walls x_t isn't written. (6) is a counterexample, **not a proposal**.

*One trio:* both ends known, everything between free. *Two coupled trios:* the same, tied only through shared energies. *Near equal energies,* n swirls: the demands leave X n(n-1)/2 free numbers; undisturbed motion fixes them.

**So this route can't work as a source of the closure,** because the demands keep the form and leave the size open, like the judged pair laws. It works as a sieve.

**What could pick a member,** in words that could be wrong: *"What is left out acts as one shared random linear motion on all that is kept, plus a force."* It suits both ends of size. A foursome then loses one by one and two by two; one swirl splitting while two merge is left out (24 to 34% of the next order in `foursomes`). PARKED: the shared motion's own time, which is the gap again. I know no statement that is forced.

## 4. Yardstick
At equal energies a trio closure gives an exchange matrix th A^T Theta A; the exact one is X inverted on sum-zero vectors. B (Theta = f^-1/2) over exact, four directions: .66, .78, 1.00, 1.85 (net 1); .33, .76, 1.95, 4.29 (net 2, unsafe). Only B was tried; nothing was chosen from it.
*Fix first:* nets that mix, last age, draws' error, the line. It can kill a form, never confirm one: (6) passes with every g.

## 5. Choices, weakest points
*Chosen:* which demands count as "all"; T per trio as the unknown; mixing, assumed; x_t, one of many (more variables, more freedom).
*Weakest:* net 2 is up to 1.3 off (3); (5) and (6) are on paper only.
*Kills the statement:* one demand of the table broken by (6). *Reopens the route:* a further exact demand at order-one exchange that isn't the ladder itself.
**Ours, searched** (*renormalisation, coarse grain, Green-Kubo, equipartition, eliminat-*): cell rescaling S2 (dead: an identity, as here); a Green-Kubo time in `version2_fading_rate_inventor_2`.
**Search summaries only:** [Canet](https://arxiv.org/abs/2205.01427); [Canet, Delamotte, Wschebor](https://arxiv.org/abs/1411.7780); [Eyink's objection, in a review](https://www.osti.gov/servlets/purl/1213657) (attribution unchecked); [the Avellaneda-Majda test, disputed](https://arxiv.org/abs/1307.6000); [Cichowlas et al.](https://arxiv.org/abs/nlin/0410064), fluctuation relation in cut Euler flow. (3), (4) are textbook; no novelty claimed.
**Not checked:** real waves, walls, helicity (a second kept quantity changes (1)). A first run of `equal.py` lacked s, a first `onetrio.py` hadn't settled; both replaced. Nothing refused, no closed file opened, repository untouched.
**Files:** `equal.py` (`equal_1.log`, `equal_2.log`), `onetrio.py` (`onetrio.log`).

---
## Lab book entry
### Demands at strong exchange (Friedrun, 28 December 2026)
**Question.** Do the exact demands at strong exchange, with "the rule may not depend on where we stop", fix how foursomes disturb a trio?
**Reasoning.** Finite net, c large: equal energies, response X = int <e e>. Leaving out swirls is a Schur complement, met by every ladder. T(1 + g(x)), x = T²/R3, keeps every demand listed.
**Outcome.** No: at least one function stays free. B fails beside small fast swirls without bound; single losses fail beside slow large ones.
**Label.** HINT, one hand, unjudged.
**What broke.** "Strong exchange on a small net stands for turbulence." "Independence of the stopping place selects." "T = Theta(R) S" for a lone trio.
**What it taught.** (1) Demands sieve, they don't build. (2) What is left out acts one by one only if it is small and fast. (3) A closure can be tested at equal energies without friction or stirring.
