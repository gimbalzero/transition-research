# Can one patch of small swirls stand for many? (Solvor, 30 December 2026)
**JUDGED (Arnbjorg, [report](../../judge/v4_one_for_many_derivation.md), whose wordings bind): UNSOUND as worded, the core SOUND WITH LIMITS.** These words replace the text below where they differ:
1. "To second order, if every patch has the same linear answer and the patches' chances are unrelated, the answers add in the brake and the chance push has 1/N of one patch's variance."
2. "If A is fed by a fixed-weight sum of followed, unrelated patches, each feeling it truly, right brake and kick need sum f² >= N (M >= N if f² = 1)." The number that doesn't change when A is rescaled is **(kick x feel²)/brake²**; mine had feel once, which is wrong.
3. "With correlated chances (C invertible) the need is f^T C^-1 f >= N. In the linear model with Gaussian chance, the twins and the pair give every two-time statistic of A, of the exchange and of the volume's small energy as the flow has them, for any N." The judge has a proof: with s = 1/sqrt N the weighted sum of the twins obeys the flow's own equation. Not the small energy instant by instant, nor single patches.
4. "Twins need their chances correlated to at least 1 - 2/N, with weights set by that correlation." So 1 - rho may be .5 for N = 4 and .125 for N = 16, not .07 and .013; and at the lower end each twin's budget is right too (checked: last lines of the log). My two objections to twins held only for weights fixed at rho = 1. The "pair" is the same thing with one sign turned.
5. "One box, or fewer unrelated boxes than patches, feeding the large swirl by fixed weights, can't have brake, kick and feel right to second order. How much that matters for a mean flow isn't known." *Withdrawn:* "open at one place", since weights with memory, a box's own response, and kick and loss through different partners aren't excluded either; and "touches only trios that reach out of a box", since a wrong large swirl is felt in every box.
6. "Tancred's card and Severin's test already have the limit, including one child for S places. Added here: the correlated-chance form of it and a weighted pair that meets it in a linear model."
*Unstated until now:* the answer is taken alike in every patch and unrelated to that patch's chance. Real swirls answer according to their state; the flow averages N such answers, twins give one. So shared chance isn't all that twins need. **Status of shared chance: an untested idea, algebra in a linear model.** Small boxes: open, no specified scheme.

**As it went to the judge.** **By hand; checked on a model solved exactly ([log](logs/one_for_many.log.txt)); no flow run.** Question and first guess from Ada. A colleague (Bergdis) tried to break the first draft before anyone judged it, and broke four of its conclusions; two of the cases below are theirs, as marked. The record: section 5.

**Answer.** Not with patches that are strangers to each other: then as many must be followed as there are. With two patches that *share their chance*, it can be done in the model, energy included. Whether real small swirls can share their chance for long enough is open.

## 1. The case
One large swirl A lies over N patches of small swirls; f_j = its pattern's value there, f_j² = 1. s_j is the product of small swirls that pushes A. Energies per volume; the exchange keeps energy:

    dA/dt = ... + (c/N) sum_j f_j s_j        small energy per volume in patch j:  de_j/dt = ... - c f_j A s_j

To second order in c, s_j = xi_j + c f_j int chi(t-t') A(t') dt': an answer to A, and a chance part xi_j, alike and strangers among the N patches. Then:
- **brake** on A: c² chi * A. The answers add, no N left.
- **kick** on A: variance c² <xi²>/N. The chances mostly cancel.
- **feel:** each patch feels A at its true strength.

## 2. Followed patches with fixed weights
A gets c sum_m a_m f_m s_m, patch m feels b c f_m A. The three demands: b sum a_m f_m² = 1; the variance of sum a_m f_m xi_m equal to <xi²>/N; b = 1.
**For followed patches that are strangers:** by Cauchy (sum a f²)² <= (sum a² f²)(sum f²), so all three need sum f_m² >= N over the followed ones. If they sample the pattern fairly, **M >= N**.
- (kick x feel)/brake² doesn't change if A is rescaled: 1/N in the flow, at least 1/M in such a scheme. Weights in the energy don't enter the motion and don't help. Nor do constant weights drawn at random without regard to the patch.
- Two of the three can always be had; energy can be kept at every instant in each case, with weight a/b on the followed patch and the rest on idle ones.
- *Without fair sampling* half may do: patches only where one pattern peaks. A second large swirl with another phase takes that away.

**For followed patches whose chances are correlated** (matrix C, C_mm = 1) the need is f^T C^-1 f >= N instead (Bergdis). That can be met by two.

| N = 16, model; all over the flow's own | large energy | energy A gets from the small | lost by each followed patch |
|---|---|---|---|
| one patch, brake and feel right | 16 | 16 | 16 |
| one patch, kick and feel right | 2.9 | 2.9 | 12 |
| one patch, brake and kick right | 1 | 1 | 16 |
| 8 strangers, brake and feel right | 2 | 2 | 2 |
| **twins**, same chance, under +A and -A, weights (1 ± 1/sqrt N)/2 | 1 | 1 | 22 and -34 |
| **two patches** under +A, chances correlated by 2/N - 1 = -.875 | 1 | 1 | 1 |

In every row what A gets the small ones pay.

## 3. The way that is open: shared chance
*Twins* part answer from chance without a law: half the weighted difference is the answer, the common part is the chance, and it is handed up at 1/sqrt N. In my first draft I wrote that their payment fails; that came from giving both the same weight.
What stands against them:
1. **Each twin's own budget is wrong,** by order sqrt N; only their weighted sum is right. Where the small swirls act on themselves, a wrong budget of each may do harm. In the linear model it can't show.
2. **The chance must stay shared.** If the twins' chances agree only by rho, the kick is too large by the factor 1 + (N - 1)(1 - rho)/2. A tenth too much allows 1 - rho = .07 for N = 4 and .013 for N = 16. Real swirls make their own chance; two copies under different A drift apart, and I don't know how fast against the life of the answer.
3. N isn't given by the equations but by how much larger the one is than the other. A patch under large swirls of several sizes has several N at once: one pair of weights won't fit all. *Not worked out.*
The pair with chances correlated by 2/N - 1 has right budgets each; I know no way to make swirls behave so.

## 4. What this says to the question on small boxes
- One box for many patches, or a few independent boxes, with fixed weights: brake, kick and feel can't all be right to second order.
- It touches only trios that reach out of a box into a larger one. Trios inside a box are followed whole.
- *How much it matters isn't known.* With brake and feel right, the kick set against the brake is e/E_A (small over large energy per volume) where the flow has e/(N E_A). That compares two terms and is no error in a mean flow. Where each factor of size holds the same energy, it doesn't fade with the size ratio.
- So the route is closed for strangers with fixed weights, and **open at one place:** can small swirls be made to share their chance?

## 5. The record
- **Tancred's card** (`ideas/round_4/tancred/card.md`, 25 December, unjudged) has the limit for one stand-in per wave: kick right if W² = T n_k, loss right if W² = T n_p, so all n equal. **Severin's test** (`ideas/round_4/test/severin.md` b, tested, not judged) confirms it at second order and shows it in Leontine's ladder. New here: M patches for N, the invariant, correlated chances.
- Tancred also parted answer from chance, by least squares from followed children, the rest played back. The pushes came out right, the payment not: lost .142 where the real ones gain .225. There the chance was played back to a patch that hadn't made it; twins make their own, and pay.
- `push/followed-swirls` and [shared streaks](shared_streaks.md) (judged): endlessly many copies under one shared swirl leave it no kick at all.
- The other versions' branches: word search only, first hits, nothing on this. Kraichnan's constrained decimation (1985) is the nearest in print by name; not read. Twins with the same noise are a standard way to lessen scatter in chance computations; no claim that anything here is new outside.

*False if:* patches of the flow aren't strangers over the life of an answer (long streaks); weights are allowed to remember or to follow A in some cleverer way than I tried; higher orders in c change the count.

## Choices
f_j² = 1 in every patch; one large swirl; second order; in the model, linear small swirls with a given stirring, nu = .05, g = 1, c = .6.
