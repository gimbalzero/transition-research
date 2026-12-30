# A swirl carried by a larger one, taken in size by size (Marit, 30 December 2026)
**JUDGED 30 December: UNSOUND as first written** (commit 7468aa3a; [report](https://github.com/gimbalzero/transition-research/blob/claude/v6-one-particle/reports/turbmom_ops/judge/carried_two_proofs_derivation.md), whose wordings bind). **This is the one repair; judged again: SOUND WITH LIMITS** (Torgunn, [report](../../judge/v5_memories_and_repair_derivation.md)). (6) couldn't be checked in full. What was wrong and what stands: section 7. The round left a question open; my answer is in [memories.md](memories.md).
**HINT: one hand, on paper; no program.** Rival in [the round on carrying](https://github.com/gimbalzero/transition-research/blob/claude/upbeat-ptolemy-prz23u/reports/turbmom_ops/push/carried/brief.md) (brief at b6565f8d). Eydis's page and the carrying exam not read. Record used: `riding-pairs`, `average-last`, `between-nets`, `followed-swirls`, `pairs-high-speed`, `few-and-rest` (all in `push/`), `judge/splits_derivation.md`, sections 7 to 9 of [page.md](page.md).

## Answer
1. **In words.** Given the course of the larger swirl, nothing it does ends a small swirl's memory: it moves it and strains it. Forgetting appears only when one averages over courses, and only by what the course does *differently* to the legs of a trio. A uniform ride does the same to all, so nothing is left.
2. **The step can be written** to second order in a weak Gaussian newcomer, with ride, strain, brake, chance push and, since the repair, what the small ones pay. It leans on one claim, (4), at every level. It meets demand 1, demand 3, and the brake side of demand 5 by hand.
3. **Repeated over ever larger swirls, it needs the small pairs as a function of the larger ones' whole courses.** I know no short description that would replace them. ~~That is a proof that pair averages can't do it.~~ It isn't: it says what *this* step uses.
4. **For a dye, a newcomer as a uniform gradient is no good at like sizes** (not shown for swirls). The first neglected piece reaches a tenth at a size ratio of about .27 to .43, and 70 to 80% of the strain comes from larger swirls nearer in size than that.

## 1. The step
Small swirls u, all smaller than the newcomer a. V: the courses of everything larger than a, given.

    du/dt = S(u; V) + a M u ,      da/dt = L_a a + B(u,u) + f_a ,      a B(u,u) + u.(M u) a = 0

M is the true coupling at the newcomer's finite wave, not its gradient. Newcomers enter in endlessly many weak pieces, so the step is first order in their number. Let r = the averages of small pairs, <..|a> with a's course imposed, g_a = a's answer, C_a = a's two-time average. To second order in the newcomer's coupling, its own free part Gaussian and independent of the small swirls:

    change of r(t)  =  1/2 int int C_a(s,s') d2 r(t) / da(s) da(s')  +  int int g_a(s,s') < d(uu)(t)/da(s)  B(s') >        (1)
    T_a(t) = <a B>  =  int Sig(t,s) C_a(t,s) ds  +  int N(t,s) g_a(t,s) ds                                                  (2), repaired
    Sig(t,s) = d<B(t)>/da(s)  (brake) ,        N(t,s) = <B(t) B(s)>  (push, its mean included)                              (3), repaired

*Repair 1.* I had taken <B><B> out of N. Where the larger courses strain the small swirls, <B> isn't zero and drives a mean a, which meets the mean B: that product belongs in T_a. In the judge's case .150 + .452 = .602, the exact value.

First term of (1): ride and strain. Second: what the small ones pay for the push. a gains T_a, the small ones lose the same T_a.
**What the first term is.** By itself, stepped to the end, it is exactly the average of r[a] over Gaussian courses a.
**What pairs in every course supply:** r[a], hence Sig and the second derivative. **Not the chance part of N,** which is an average of four small swirls, nor the second term of (1).

**Closing N, one physical claim:** *a chance excess of a small pair fades as a nudged one does, and at one time small swirls are Gaussian given the larger courses.* With U(t,s) the pair law's own evolution of a small change:

    Sig(t,s) = B U(t,s) M r(s) ,        N(t,s) = B U(t,s) [r r + r r](s) B + <B(t)><B(s)>                                   (4)

One U in both. At equal energies E and without a straining course (r = E times one, <B> = 0), with g_a = C_a/E, the two parts of (2) then cancel, so equal sharing holds there; under strain it isn't shown. With separate legs in one and joint pairs in the other it would not. The claim is exact where all energies are equal; elsewhere it could be wrong.

**Repair 2: what the small ones pay.** The energy account settles the direct part. For one trio a, b, c let X = <a u_b u_c>. Exactly, a, b and c receive A_a X, A_b X, A_c X at the same instant, and X is (2) with u_b u_c in place of B:

    X(t) = int [d<u_b u_c>(t)/da(s)] C_a(t,s) ds + int < u_b u_c (t)  B(s) > g_a(t,s) ds                                     (5)

How X is *shared* is forced by the energy account; its *value* rests on (4), so a balance that closes is no evidence for (4). Put into the balance of the small pairs, P being the small law (not written out here), P' and P'' its first and second variation, dr the change in one course and < > the average over courses:

    d<dr>/dt = P' <dr> + <a (M u u + u M u)> + 1/2 P'' : <dr dr>                                                              (6)

The middle term is (5), for every pair and not only for like waves. The sum over a trio is zero as A_a + A_b + A_c = 0, and P, P', P'' hand nothing in or out in total. So **energy balances, trio by trio for all trios with a.**
<dr dr> has two parts: nudge by nudge, from C_a, known; and nudge by a's push times chance excess, which is again (4), with the excess treated like a nudge *also in P''*. **The account doesn't force that last part;** it is the claim (4), stretched once more.
There is no separate closure for the small ones among themselves: every trio has a largest member and is counted when that one enters.

## 2. Three cases by hand
**Demand 1, endless ride.** M = i k.V on a wave k, V(t) any function. A small pair u_k u_k* picks up exp(-i int k.V) and its opposite: 1. So r[a] doesn't depend on a, its second derivative is zero, Sig = 0, and B, which is of the order of the newcomer's wave, vanishes. For two small swirls k and p that push a finite a (k + p + q = 0) the phase left is that of q, and a rides with it: also 1. Any law of V, since each course is taken alone. **Met** for a ride that is given; the first term of (1), stepped to the end, stands for Gaussian courses only.
It would fail with (4) read after averaging over V: each leg then fades as exp(-k²V²t²/2) and the push on a is lost with it.

**Demand 3, weak exchange, all losses, a unstirred.** Trio with couplings A_a + A_b + A_c = 0, losses n, energies E. To first order U = exp(-(n_b+n_c)t), g_a = exp(-n_a t), so

    T_a = A_a [ A_a E_b E_c + A_b E_a E_c + A_c E_a E_b ] / (n_a + n_b + n_c)

which is the exact first order for all three legs. With E_a = 0 the first part, the chance push, is all there is. **Met; without N it is failed at once.** The small legs get A_b/A_a and A_c/A_a times this, by (5).

**Demand 5, brake and forgetting apart.** Add a ride V beside the newcomer. The brake is Sig = B U M r with U that of the *pair* b, c: the ride leaves it alone. A leg on its own forgets the ride as k²V². In (2) that number appears nowhere. In copies closed on pairs both hold the same integral (`riding-pairs`, N1). **Brake side met,** because the course is given. The carrying side, a wave of finite length with all its neighbours, isn't worked out.

**The other demands.** *2, a swirl nothing can change:* **only if its courses are Gaussian;** for one frozen at +V or -V the first term gives .172 against .25 at V = 1 (judge). *4, energy:* balances by (5) and (6). *6, possible averages:* N(s,s) is a square and r is an average over courses, but I have **no proof** that (4) keeps N or r possible at all times. **Not shown.**

## 3. What this step needs when it is repeated
Take the step twice: first a, then a larger one, A.
1. The step for A needs dr/dA and d2r/dAdA, r already averaged over a. So the law after the first step must be known in *every* course of A. That is r as a function of whole histories, not an average.
2. ~~Could it be rebuilt from averages? No, by the record.~~ **Withdrawn.** The example I used has two flows with different stirring and one ride that isn't Gaussian. It says nothing against a rule told the stirring or the answers, nor against one that shares my own claim of Gaussian newcomers.
3. To second order in the course C_a is enough. What it leaves out begins at fourth order in strain times lifetime, by estimate of order one for like sizes.

**Count.** Unknowns: r for every pair, for every history of M larger waves over T time steps, thus a function of M x T numbers. Equations: (6), one for each, with (4) assumed. Nobody can store it. The one way I know is to draw courses: follow the large swirls and keep a table of small pairs beside each. With every trio's largest member followed, that is all swirls but those never largest. `average-last` counted this as far dearer than the flow between walls.
**Not excluded:** a rule that isn't built on averages at places, or one that finds what of a course matters for small pairs in a few numbers. I know no exact one.

## 4. At which size ratio does a gradient fail?
A test case that can be done by hand: a dye with spectrum k^(-n), carried by one weak wave q that changes fast, all directions equal. e = q/k, m the cosine between q and k. Exact gain of k against the uniform gradient:

    exact:  k²V² < (1-m²) [ (1 + 2em + e²)^(-n/2) - 1 ] >  =  k²V² [ c2 e² + c4 e⁴ + ... ] ,      gradient: c2 e² alone

With l = n/2: c2 = n(n-3)/10, c4 = < (1-m²) [ (2/3) l(l+1)(l+2)(l+3) m⁴ - 2 l(l+1)(l+2) m² + l(l+1)/2 ] > / < 1-m² >. Both vanish for n = 0 and n = 3, as they must (nothing flows for equal shares).

| n = 11/3 | c4/c2 | a tenth is missed at e |
|---|---|---|
| all directions averaged | .54 | .43 |
| q across k (m = 0) | -1.42 | .27 |
| ~~along one line, no angles~~ a toy: with volume kept, nothing is gained along that line | 3.15 | .18 |

The average flatters: directions cancel. In shear they don't.
For k^(-11/3) in each wave, the squared strain from waves below e is the part e^(4/3) of all from waves below k: .32 at .43 and .17 at .27. **So 68 to 83% of the strain by larger swirls lies where the gradient is off by more than a tenth.** A dye has no pressure and no stretching; I expect the same powers for swirls, not the same numbers.
**The chance push isn't ruled by size at all.** Against the brake it is E_k/E_q, energy of a small wave over that of the large one. For k^(-11/3) that is e^(11/3), a tenth at e = .53. For a large swirl that nothing stirs it is everything.

## 5. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Newcomers weak and many, step first order | endless box; a numerical limit |
| Newcomers Gaussian when they enter | nothing beyond first order in their number. **Gap** where few large swirls hold most energy, as near a wall |
| Order of entry: the largest member of a trio is the course | nothing. Same to second order for any order, differs beyond. **Gap** |
| "Size" by the wave; between walls, by the wave in the plane | nothing between walls. **Gap** |
| One-time Gaussian small pairs; excess behaves as a nudge, (4), also in (6) | equal sharing asks for *one* U in both; the claim itself isn't forced. **Gap** |
| The same Gaussian claim at every level | nothing, and it can't be exact twice in a row: pairs Gaussian in each course aren't Gaussian once averaged over courses. **Gap** |
| Newcomer's free part independent of the small swirls | nothing beyond the first order. **Gap** |
| U: joint pair law, or separate legs in both | nothing. Both keep equal sharing and the ride. **Gap** |

## 6. What I would tell the round
Given what carries and strains a small swirl, its motion is exact; forgetting comes from averaging over that. The step above does this size by size, but it stores courses. What a rule would have to be told instead is worked out in [memories.md](memories.md).

## 7. The repair in short
| Judge's finding | Done |
|---|---|
| (2) drops a mean product | put in; the judge's case comes out |
| what the small ones pay isn't closed | direct part closed by the energy account, (5); one indirect part rests on (4) and isn't forced |
| section 3, point 2 excludes less than said | withdrawn, and with it "it can't be done on pair averages" as a finding of this page |
| equal sharing, demand 2, demand 5, section 4 | limits written in where they stand |

**Still stands (judge's words):** "To second order in a weak Gaussian newcomer, the change of the small pairs is a term from the newcomer's two-time average plus a term from the small swirls' answer to it. Repeated over ever larger swirls, this recursion needs the small pairs as a function of the larger swirls' whole courses; no short description is known to us that would replace it."
**Not checked:** (5) and (6) by a second hand; pressure; a wall; averages that stay possible; (4) away from equal energies. With the whole function in place of its first correction, the ratios of section 4 are .41, .28 and .17 (judge).
