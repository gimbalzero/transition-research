# Swirls that are followed, not averaged (Hildrun, 28 December 2026)
Read at b7e14fbb. **JUDGED (Ermlind, [report](../../judge/push_followed_swirls_derivation.md), whose wordings bind): sound with limits for sections 1, 3 (algebra) and 5; unsound: form A's "trio's first slope", "the tree is forced", and finding 1 without its scope. Neither form may be frozen.** No scored flow, no measured number, nothing fitted. Programs: `bound.py`, `roles.py`, `lossrange.py`, `walls.py`, logs beside them.

## Findings
1. Memory without a cap is easy: march real copies. **The price is that something random must be followed.** Copies whose averages close on pairs alone can't also be carried harmlessly by large swirls through the true coupling. This holds for couplings that differ by trio and for any number of copies (section 1).
2. Carrying and shuffling can be had together in two ways. **A:** copies share their large swirls. The energy account then forces a family tree, and it costs more than a simulation. **B:** the largest swirl of a trio doesn't carry. This closes on pairs and needs no cap, but the drain of a very large swirl starts 7/4 too fast.
3. Neither is ready as our equation. In neither did I prove that memory ends.

## 1. What can't be had
Copies a = 1..n, frozen couplings. A very large swirl d of speed V^d turns wave k of the copies by the matrix k.V^d M_k^d. Energy makes M hermitian. phi is the coupling of one trio k = p + q of like-sized swirls, |phi| = 1; M_k, M_p, M_q act on its three legs.

**T1, exact carrying.** Harmless for all V means M_k^d phi = M_p^d phi = M_q^d phi. Then M_k^d M_k^e phi = M_p^e M_q^d phi = M_k^e M_k^d phi, so the M commute wherever phi lives. *Copies fall into groups. Inside a group any shuffling is allowed; the whole group rides one common speed.* Couplings may differ by trio, which our archive didn't cover.

**T2, nearly harmless, any n.** Let D^d = M_k^d - M_p^d and D'^d = M_k^d - M_q^d on phi, d1 = sum |D^d phi|², d2 = sum |D'^d phi|², and sum M^d M^d = kappa (equal loss in all copies). By hand,

    [M_k^d, M_k^e] phi = (D'^d D^e - D^e D'^d) phi     ->     1 - X/U <= (2/kappa) (sqrt d1 + sqrt d2)²

U and X are the uncrossed and crossed fourth-order terms of the answer. A pair equation of Kraichnan's kind drops X. With X = 0 an equal-sided trio keeps at most 1 - (kappa/16) k²v²t² of itself at early age, v² being the strength of each velocity component. **No n appears, so many copies don't help.** The factor isn't sharp (Kraichnan's own copies lose 24 times that). Check: 1500 random cases, the left side at most .12 of the right.
*Scope:* frozen couplings, uniform-speed limit, fixed places.

**T3, what this costs.** So with pairs alone, a large swirl's carrying must fade (kappa -> 0). Its cross terms with stretching then fade too (Cauchy-Schwarz). For small round swirls of strength u'² per component, the first slope of the large swirl's drain, in u'² p², is:

| exact | carrying gone, the rest at full strength |
|---|---|
| .4 | .7 |

*Pairs alone, harmless carrying, exact first slope trio by trio: any two, not three.*

**T4, two dimensions.** Energy and squared vorticity fix a trio's three coefficients up to one number, (q²-p², k²-q², p²-k²). Carrying can't be weakened apart from the exchange. There, copies on pairs with both laws can't be harmless at all, unless large swirls also stop exchanging. By hand.

**T5, starting anew.** At a fresh start averages of three are zero, so the exchange grows from zero as age. Restarted every T, its mean goes to zero with T. T is a free number and restarting is a cut. So it's no way out.

## 2. Form A: families
**Assumed:** *a swirl shares its larger swirls with its siblings, and like-sized siblings may be swapped.* Two sizes; S is the set of shared large waves:

    dU/dt = G + nu U'' - d/dy [ <uv>_S + (1/n) sum_a <uv>^a ]
    dV/dt   = L[U] V + { N(V,V) + (1/n) sum_a [ N(V,u^a) + N(u^a,V) + N(u^a,u^a) ] }  on S
    du^a/dt = L[U] u^a + { N(V,V) + N(V,u^a) + N(u^a,V) + sum_bc phi_abc N(u^b,u^c) }  off S

G: driving force. nu: viscosity. V: shared swirls. u^a: the smaller ones in copy a. N(u,v) = -P (u.grad) v, P the pressure projection. L: exact linear motion on U with no slip. phi: random, symmetric in a, b, c, sum_bc phi² = 1. Repeat inside each copy for more sizes.

**Why a tree is forced.** Let N_p equal copies hold the large swirls, and let passenger group g ride sum_b C_gb u^b with sum_b C_gb² = 1 (right strength). If stretching is kept coherent, the same mixture must pay for its passengers. Right strength and right payment for every force give C C^T = 1, and as many groups as large copies. *After a turn of the copies, each large swirl has its own passengers.* So copies multiply at every step down in size.

- **Chosen:** S, the size step, n. These are numbers.
- **Limit n -> infinity:** pair equations hold for the u^a *given the path of V*. V is still followed. T1 and T2 say why.

## 3. Form B: the largest doesn't carry
**Exact fact:** a trio's exchange is a sum of three parts, one for each swirl acting as carrier. Each part alone keeps the energy of the two it carries, also between no-slip walls (check: 6e-16).
**Assumed:** *a swirl isn't carried by one larger than itself and its partner; strangers do the rest.*

    du^a/dt = L[U] u^a + sum_bc phi_abc N°(u^b,u^c),       dU/dt = G + nu U'' - d/dy (1/n) sum_a <uv>^a
    N°_k(u,v) = - sum_{p+q=k} r P (u_p.grad) v_q,           r = 0 if |p| < min(|k|,|q|), else 1

Between walls |p| is the size of the wave in the plane. For n -> infinity, by Kraichnan's argument (used, not proved), with N_s(u,v) = [N°(u,v) + N°(v,u)]/2, C the two-time average and G(t,s) the average answer to a nudge (not the driving force):

    dG/dt = L G + int_s^t Q(t,r) G(r,s) dr,                Q(t,r) g = 4 < N_s(u(t), G(t,r) N_s(u(r), g)) >
    dC(t,s)/dt = L C + int_0^t Q(t,r) C(r,s) dr + int_0^s F(t,r) G(s,r)^H dr,       F = 2 < N_s(u,u) N_s(u,u)^H >

< > joins only equal copies, each pair giving C. A Gaussian start at t = 0; R(t) = C(t,t).

- **No fitted number, but a chosen rule.** Any r that fades like |p|/|k| would do, so a free function hides in "largest".
- **Forgetting no longer grows with the largest size.** The first slope of its rate for energy ~ p^(-5/3), by partner (wave of size 1, arbitrary units, sizes 1e-3 to 1e3):

| partner size | below 1/2 | 1/2 to 2 | above 2 |
|---|---|---|---|
| true coupling | 98.6 | .55 | .25 |
| B | **-.02** | .28 | .43 |

 Larger swirls slightly *feed* the answer.
- **Weakest points:** the 7/4 of T3; a large swirl's shear isn't felt as shear; circulation and, in 2-D, squared vorticity aren't kept; "in the plane" ignores height.
- **Known neighbour:** by its abstract, Kraichnan 1964 altered the equation to remove the convection of small swirls by large ones and obtained the Kolmogorov spectrum. I haven't read the paper. No novelty is claimed.

## 4. The demands

| | A | B |
|---|---|---|
| Energy per trio | yes (shared swirls count once, copies 1/n) | yes, even per carrier |
| Uniform carrying, exactly uniform speed | yes | yes |
| Very large slow swirl | yes if in S; like-sized shuffled ones still do harm | yes, no forgetting; but see T3 |
| Linear motion in U | exact | exact |
| No slip | yes | yes |
| Possible averages | yes, finite n | yes, finite n; for n -> infinity as far as Kraichnan's argument goes |
| Trio's first slope | exact with a shared member and among siblings | **no** |

Four copies on a small made-up wall net with U solved: total energy balances to 2e-10 to 3e-10, falling about 15-fold as the step halves.

## 5. Does memory end?
- **Bounded, always, without a cap:** C(t,s) R(s)^-1 C(t,s)^H <= R(t), since both are averages of something that exists. Between walls total energy obeys dE/dt <= 2 sqrt E - nu (pi²/2) E (friction units), so E stays below 16/(pi^4 nu²) or its start value.
- **Nothing is cut.** Marched copies hold memory in their state; B's pair equations need their whole past.
- **An end isn't proved** for either. Mixing would give it. The answer G isn't bounded by the line above, and large swirls feed it in B.

## 6. Cost and meaning at Re_tau 180

| | core hours | growth with speed |
|---|---|---|
| one true simulation (our archive's count) | about 70 | at least Re³ (textbook) |
| A or B as n copies | about 70 n or more; B's rule also spoils fast transforms | the same; A's full tree worse |
| B, n -> infinity, steady | **guess 10 to 30**, untimed: 3e10 operations a sum, 60 ages, 3 sums, 10 to 20 rounds, plus answers | direct sums about Re^6 or worse |

A is a simulation with extra copies. B's limit is an equation: one height grid, one set of averages, no draws. It is the equation of *another* fluid. If its steady memory doesn't end, the time march costs far more than our line of 30.

## 7. Cheapest tests, for somebody else
- **B:** solve its pair equations for settled round flow over a wide range of sizes, minutes to an hour. *Kills the form:* no settled answer, C that doesn't fade, or hand-down that depends on the largest size. Then, with the line fixed first, its hand-down against the exact one on a small net with one large swirl; 7/4 at the start predicts a clear miss.
- **A:** a net with one large swirl, n = 2, 4, 8. *Kills:* the exchange still moves with n or with the border.
- **T2:** a second hand on four lines of algebra.

**PARKED:** replace A's shared field by the shared *gradient* seen at each size, a few numbers instead of a field. Missing: its law of motion. Near Evander's walk in size (`ideas/round_4/evander/card.md`).

## 8. Not checked
The n -> infinity limits against draws; settled states; accuracy; ties in size; T4 by program; couplings that vary in time; 3-D helicity (B breaks it per trio).
*Searched in ours:* random coupling, copies, carrier, shared, helicity. Hits: `push/system-behind`; its judge's remark on roles kept apart, the seed of B; `ideas/round_4/rosalind/card.md` (strangers on shared streaks, stopped because strangers' long waves scramble: T2 says why).
**Sources.** [Eyink & Frisch](https://arxiv.org/abs/1011.2383), searched by word; [Kraichnan 1964](https://apps.dtic.mil/sti/html/tr/AD0603628/index.html), search summary of the abstract only; [Hu & Rosenhaus](https://arxiv.org/abs/2303.03421), search summary only.

---
## Lab book entry: 12-28, swirls followed instead of averaged (Hildrun)
**Question.** Is there a system of followed swirls that keeps all memory, needs no cap, and isn't disturbed by large slow swirls?
**Reasoning.** Harmless carrying asks

    M_k phi = M_p phi = M_q phi,        nearly:  [M^d,M^e] phi = (D'^d D^e - D^e D'^d) phi

so couplings commute, up to the damage, for any number of copies. A common speed is random and must be followed; paying for coherent stretching then forces one family per large swirl. Or split each trio by who carries, and drop the largest as carrier.
**Outcome.** HINT, one hand. Families: dearer than a simulation, with a chosen border. Largest doesn't carry: closes on pairs, no cap, no fitted number, but a very large swirl's drain starts at .7 instead of .4 u'² p². Memory is bounded in both, its end unproved.
**Broke on.** "A large swirl's carrying can be dropped at no cost." Its cross term with stretching is part of the exact slope.
**Taught.** (1) More copies don't cure carrying. (2) Pairs alone, harmless carrying, exact first slope: two of three. (3) Pressure takes .6 off the bare 1.0; carrying supplies half of that (.3), and it is lost with it. (4) A restart is a cut. (5) Existence bounds memory; it doesn't end it.
**Unsure.** Couplings that vary in time; whether B settles; a law for a shared gradient.
**Files.** `page.md`, four programs, logs.
