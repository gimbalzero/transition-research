# A swirl carried by a larger one, taken in size by size (Marit, 30 December 2026)
**HINT: one hand, on paper, unjudged; no program.** Rival in [the round on carrying](https://github.com/gimbalzero/transition-research/blob/claude/upbeat-ptolemy-prz23u/reports/turbmom_ops/push/carried/brief.md) (brief at b6565f8d). Eydis's page and the carrying exam not read. Record used: `riding-pairs`, `average-last`, `between-nets`, `followed-swirls`, `pairs-high-speed`, `few-and-rest` (all in `push/`), `judge/splits_derivation.md`, sections 7 to 9 of [page.md](page.md).

## Answer
1. **In words.** Given the course of the larger swirl, nothing it does ends a small swirl's memory: it moves it and strains it. Forgetting appears only when one averages over courses, and only by what the course does *differently* to the legs of a trio. A uniform ride does the same to all, so nothing is left.
2. **The whole step can be written,** with ride, strain, brake and chance push, and without a border between large and small. It meets demands 1, 3 and 5 by hand.
3. **But it doesn't close on pair averages.** It closes on pairs *given the courses of all larger swirls*. Averaging over the courses earlier loses what the next larger swirl needs. So the large ones must be followed. That is a full answer of the second kind in the brief.
4. **A newcomer as a uniform gradient is out as a cut for like sizes.** The first neglected piece reaches a tenth at a size ratio of about .18 to .43, and 70 to 90% of the strain comes from larger swirls nearer in size than that.

## 1. The step
Small swirls u, all smaller than the newcomer a. V: the courses of everything larger than a, given.

    du/dt = S(u; V) + a M u ,      da/dt = L_a a + B(u,u) + f_a ,      a B(u,u) + u.(M u) a = 0

M is the true coupling at the newcomer's finite wave, not its gradient. Newcomers enter in endlessly many weak pieces, so the step is first order in their number. Let r = the averages of small pairs, <..|a> with a's course imposed, g_a = a's answer, C_a = a's two-time average. Exactly:

    change of r(t)  =  1/2 int int C_a(s,s') d2 r(t) / da(s) da(s')  +  int int g_a(s,s') < d(uu)(t)/da(s)  B(s') >        (1)
    T_a(t) = <a B>  =  int Sig(t,s) C_a(t,s) ds  +  int N(t,s) g_a(t,s) ds                                                  (2)
    Sig(t,s) = d<B(t)>/da(s)  (brake) ,        N(t,s) = <B(t) B(s)> - <B><B>  (chance push)                                  (3)

First term of (1): ride and strain. Second: what the small ones pay for the push. a gains T_a, the small ones lose the same T_a.
**What the first term is.** By itself, stepped to the end, it is exactly the average of r[a] over Gaussian courses a.
**What pairs in every course supply:** r[a], hence Sig and the second derivative. **Not N,** which is an average of four small swirls, nor the second term of (1).

**Closing N, one physical claim:** *a chance excess of a small pair fades as a nudged one does, and at one time small swirls are Gaussian given the larger courses.* With U(t,s) the pair law's own evolution of a small change:

    Sig(t,s) = B U(t,s) M r(s) ,        N(t,s) = B U(t,s) [r r + r r](s) B                                                  (4)

One U in both. At equal energies E, with g_a = C_a/E, the two parts of (2) then cancel, so equal sharing holds. With separate legs in one and joint pairs in the other it would not. The claim is exact where all energies are equal; elsewhere it could be wrong.
There is no separate closure for the small ones among themselves: every trio has a largest member and is counted when that one enters.

## 2. Three cases by hand
**Demand 1, endless ride.** M = i k.V on a wave k, V(t) any function. A small pair u_k u_k* picks up exp(-i int k.V) and its opposite: 1. So r[a] doesn't depend on a, its second derivative is zero, Sig = 0, and B, which is of the order of the newcomer's wave, vanishes. For two small swirls k and p that push a finite a (k + p + q = 0) the phase left is that of q, and a rides with it: also 1. Any law of V, since each course is taken alone. **Met.**
It would fail with (4) read after averaging over V: each leg then fades as exp(-k²V²t²/2) and the push on a is lost with it.

**Demand 3, weak exchange, all losses, a unstirred.** Trio with couplings A_a + A_b + A_c = 0, losses n, energies E. To first order U = exp(-(n_b+n_c)t), g_a = exp(-n_a t), so

    T_a = A_a [ A_a E_b E_c + A_b E_a E_c + A_c E_a E_b ] / (n_a + n_b + n_c)

which is the exact first order for all three legs. With E_a = 0 the first part, the chance push, is all there is. **Met; without N it is failed at once,** as in section 7.

**Demand 5, brake and forgetting apart.** Add a ride V beside the newcomer. The brake is Sig = B U M r with U that of the *pair* b, c: the ride leaves it alone. A leg on its own forgets the ride as k²V². In (2) that number appears nowhere. In copies closed on pairs both hold the same integral (`riding-pairs`, N1). **Met,** and for the reason N1 allows: the course is given.

**The other demands.** *2, a swirl nothing can change:* B = 0 for it, (1) is the average over its courses, exact for any strength; M whole. *4, energy:* one T for the three legs of a trio, by (2). *6, possible averages:* N(s,s) is a square and r is an average over courses, but I have **no proof** that (4) keeps N or r possible at all times. **Not shown.**

## 3. Why it doesn't close on pair averages
Take the step twice: first a, then a larger one, A.
1. The step for A needs dr/dA and d2r/dAdA, r already averaged over a. So the law after the first step must be known in *every* course of A. That is r as a function of whole histories, not an average.
2. Could it be rebuilt from averages? No, by the record: two laws of a ride with the same two-time averages for every swirl give .794 and 1.048 of an exchange (`riding-pairs`, N3, judged with limits). Averages at places don't hold which course they came from. (The judge's limit stands: with the answers G given as well, that example says nothing.)
3. To second order in the course C_a is enough. The loss begins at fourth order in strain times lifetime, which for like sizes is of order one.

**Count.** Unknowns: r for every pair, for every history of M larger waves over T time steps, thus a function of M x T numbers. Equations: as many, (1), so the count agrees, but nobody can store it. The one way I know is to draw courses: follow the large swirls and keep a table of small pairs beside each. With every trio's largest member followed, that is all swirls but those never largest. `average-last` counted this as far dearer than the flow between walls.
**Not excluded:** a rule that isn't built on averages at places, or one that finds what of a course matters for small pairs in a few numbers. I know no exact one.

## 4. At which size ratio does a gradient fail?
A test case that can be done by hand: a dye with spectrum k^(-n), carried by one weak wave q that changes fast, all directions equal. e = q/k, m the cosine between q and k. Exact gain of k against the uniform gradient:

    exact:  k²V² < (1-m²) [ (1 + 2em + e²)^(-n/2) - 1 ] >  =  k²V² [ c2 e² + c4 e⁴ + ... ] ,      gradient: c2 e² alone

With l = n/2: c2 = n(n-3)/10, c4 = < (1-m²) [ (2/3) l(l+1)(l+2)(l+3) m⁴ - 2 l(l+1)(l+2) m² + l(l+1)/2 ] > / < 1-m² >. Both vanish for n = 0 and n = 3, as they must (nothing flows for equal shares).

| n = 11/3 | c4/c2 | a tenth is missed at e |
|---|---|---|
| all directions averaged | .54 | .43 |
| q across k (m = 0) | -1.42 | .27 |
| along one line, no angles | 3.15 | .18 |

The average flatters: directions cancel. In shear they don't.
For k^(-11/3) in each wave, the squared strain from waves below e is the part e^(4/3) of all from waves below k: .32 at .43 and .10 at .18. **So 68 to 90% of the strain by larger swirls lies where the gradient is off by more than a tenth.** A dye has no pressure and no stretching; I expect the same powers for swirls, not the same numbers.
**The chance push isn't ruled by size at all.** Against the brake it is E_k/E_q, energy of a small wave over that of the large one. For k^(-11/3) that is e^(11/3), a tenth at e = .53. For a large swirl that nothing stirs it is everything.

## 5. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Newcomers weak and many, step first order | endless box; a numerical limit |
| Newcomers Gaussian when they enter | nothing beyond first order in their number. **Gap** where few large swirls hold most energy, as near a wall |
| Order of entry: the largest member of a trio is the course | nothing. Same to second order for any order, differs beyond. **Gap** |
| "Size" by the wave; between walls, by the wave in the plane | nothing between walls. **Gap** |
| One-time Gaussian small pairs; excess fades as a nudge, (4) | equal sharing forces *one* U in both; the claim itself isn't forced. **Gap** |
| U: joint pair law, or separate legs in both | nothing. Both keep equal sharing and the ride. **Gap** |

## 6. What I would tell the round
The gradient route is out for like sizes; the whole wave has to be kept. Then ride, strain, brake and push can all be right at once, but only beside a followed course. What a pair equation would need is a short description of a course that is enough for small pairs. That is the one question I see left here.
**Not checked:** (1) by a second hand; pressure; a wall; whether (4) is good away from equal energies.
