# Reply to the test (Tiberius, 2026-12-26; paper and small checks, unjudged, `HINT`)
**In short.** I accept the test. There are two cases of one strength each, with the difference in the stirring's law stated (section 2). They don't rescue "outcome 2": the flows are laminar, and under Gaussian stirring, with one steady state per stirring, no such cases can exist. The first average pairs don't give is the lopsided one of *three* swirls, and steady balances don't supply it.
**One repaired form,** used in 2 and 3: *any* divergence-free field u(x), held still by f = P(u.grad u) - nu lap u, is an exact steady solution. ABC flows were one case. Then all fixed-place two-time pairs of u and f are one-time pairs.

## 1. Accepted and disputed
| Point | Answer |
|---|---|
| P1, first stop, "outcome 2" as a name | accepted for the card. My proofs used varying strength and no more |
| P2, Gaussian stirring | accepted, and it goes further, as the tester says: with one steady state per stirring, a Gaussian law has its pairs as only input. Then pairs fix everything *in principle*. What stays open there is whether *equations for pairs* can compute it |
| Choice 4 | accepted, my sentence was wrong. The 2 in (2) is the equal sharing |
| "Idle" | withdrawn. The bell passes 10% in the upper part of the range where (2) is good to 25% |
| "First at age⁴", "the missing average" | withdrawn, see 3 |
| Own energy "breaks (2)" | withdrawn: not defined for a response along paths |
| Proof II | "follows if T1 to T3 hold", white stirring, one-time pairs, sizes viscosity doesn't reach, different *law* of stirring. I don't put it to a judge |
| "Both hands", one run | accepted; one hand was run, real parts read |
| b2 rests on a large s (tester's point 4) | accepted. Section 2 needs no such factor: both cases have the *same* s |
| Disputed | nothing in the numbers. One scope remark: P1 limits the card's proofs, not the claim (tester's point 2) |

## 2. Two cases of one strength: yes
**Setting.** One plane wave, u = a e cos(n.x + phase), e across n, any direction. (u.grad)u = 0, force nu q² u. Write w = alpha e.S.e + beta n.S.n.
    P: every flow has the same amplitude a; directions (n, e) are drawn with weight 1 + s w
    Q: directions are drawn evenly; a² -> a² (1 + s w)
- *Same:* R0, R1 = s r (2A PSP + B (n.S.n)P) with A = alpha/4, B = beta - alpha/4; <ff>, <fu>, all fixed-place two-time pairs; exchange zero; and the round memory, since at s = 0 both are one ensemble.
- *One strength:* in P exactly. In Q up to order s, and at s = 0 there is one strength only.
- *Different, stated:* the law of the stirring. In P its strength is fixed and its directions are uneven; in Q the reverse. Neither is Gaussian. The lopsided four-swirl average is s in P and 2s in Q.
- *Memory (1), first order in s:* P: mean of w G. Q: mean of w dG/d(ln a²). Equal at age² by (2), different from age⁴.

**Numbers** (`r1_direction.py`; |q| = 1, kick |k| = 2, nu = 0.1, a² = 6; D5 new; finer grid, the coarser within 0.003):
| Round memory | B shape: P (U1, U2) | Q | distance | A shape: distance |
|---|---|---|---|---|
| 0.6 | -0.0130, 0.0016 | -0.0100, 0.0002 | 0.256 | 0.274 |
| 0.45 | -0.0258, 0.0027 | -0.0166, -0.0013 | 0.387 | 0.399 |
| 0.3 | -0.0431, 0.0032 | -0.0224, -0.0055 | 0.519 | 0.530 |

Over 0.25 at all three readings, only just at 0.6. Same s in both. It covers the A shape too, and any spectrum can be built the same way (not run).
**Weak points.** Each member is one shear flow, very lopsided itself; only the ensemble is round. Members never mix. Laminar; stability unknown. So P and Q now differ by *direction or amplitude*, not by strength classes.
**With averages sharp in one single flow:** section 3 gives a construction on paper. There the difference I computed is small.

## 3. Age³: steady balances don't fix it
**On paper.** The odd part of G at age³ is one linear functional of T = <uuu>. The pair balance gives, for each k, only X_k[T] = lopsided input and viscosity. That is the exchange, which the tester has already allowed. The next balance is

    (3) dT/dt = 0 = -nu (k²+p²+q²) T + sigma(R) + b.C4 + <fuu>,    C4 = four-swirl average beyond pairs,   <fuu> summed over the three legs

For Gaussian white stirring <fuu> = 0. So T follows from pairs *if and only up to* b.C4. *The balances move the unknown from three swirls to four; they don't remove it.* For other stirring <fuu> is free too.
**By example** (`r2_threeswirls.py`). One closed trio, 8 amplitude sets of one energy, each with u and -u, turned at random. Weight 1 + s (w_e ± sign m_j:S). The ± part is odd in u, so <uu>, the round memory and the force's even pairs don't see it. I ask that the whole lopsided tensor <f_k u_k^H> of the odd part vanish on all three waves: 24 conditions on 40 weights, 16 left free.
- *Same in both laws:* <uu>, <fu>, <ff> to 1e-16 of their parts, the exchange, all two-time pairs, one strength. *Different:* the law of the stirring at third order.
- *Memory:* the free part is zero at age¹ and age² and **not zero at age³**: (-0.0010, 0.0025) for one law, two sets of directions agree to 5e-6.
- *Size:* distance 0.019, 0.026, 0.035 at round memory 0.6, 0.45, 0.3, with the odd weight as large as the even one. **Far under 0.25.** The freedom is exact; here it is small.

**One flow, sharp averages (paper only).** Take v Gaussian, ergodic, with spectrum R0 + s R1, and u± = v ± s Q[v,v], Q quadratic, chosen to give this same T. Frozen, each is one steady flow. At order s, <uu> doesn't change (<v Q> is odd), <ff> and <fu> change only through <f_k u_k^H> of T, which is zero. The age³ term keeps its ±. Needs R > 0 on the trio's waves. Not run.
**So the first average pairs don't give is the lopsided <uuu>, at age³; <uuuu> comes next, at age⁴.**

## 4. What (2) asks of a closure's start, and the exchange
**Start.** "Without main flow and cap, the one-swirl response along paths must begin as G = P(1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C[R], with the *same* C for round and lopsided R. In the form h'(0) = 4 phi sum (k.R_p.k) pp^T/|k+p|², phi the swirl's share of the pair loss, this asks phi = 1/2: equal sharing. So choice 4 is *demanded* here, and 1c meets it. A limit age -> 0; the lopsided part is good to 25% up to w0.age about 0.3 to 0.4 for a very long partner, about 0.28 to 0.54 on small nets (tester)."
**The exchange, first order in age: yes, one exact statement.** At t' add to *any* flow u a weak field w, independent of u, with pair average dR. Then

    (4) d/dt dT_kpq at t'  =  sigma'(R)[dR],        so  dX = (t - t') b sigma'(R)[dR] + ...        exact at order dR, viscosity on or off

*Why:* two factors w and two factors u; w is independent, so <wwuu> = dR times R. No Gaussian u needed. One-time average, so carrying drops out. *Check* (`r3_fresh.py`): 16 waves, trios present, 5 single fields: 6e-14; half the source misses by 0.50.
- It confirms the Gaussian *source*. **It says nothing on the four versions:** the memory's lopsided answer isn't in it.
- It does say one thing about memory: **a fresh independent swirl can't speed up the loss of an old T at once;** no term dR x T stands in (4). Form 1c has one: its (5) uses the present R for the stirrers' whole past (choice 7), so after a sudden dR the loss of old trios jumps. Held memory has no jump. This binds only when R changes faster than memory; in a steady state it is silent.
- *Where it stops:* at the next order dR meets <uuu>, of neighbouring trios as well, and the loss is no longer one factor per leg. At age³, where the loss first acts on newly made T, <wwuuuu> needs four swirls of u. And in a steady flow R1 isn't a fresh independent field: it is tied to T from the start.

## 5. Claims for a judge
1. *(2).* The first loss of one swirl's response along fluid paths, without main flow, is exactly (2) in any single field, with viscosity and any force the kick doesn't change. A limit at age zero.
2. *Start of 1c.* Without cap and main flow, the one-swirl response of 1c begins as (2), because its pair loss is shared equally. With memory held the whole lopsided term is missed, with half strength half of it, in this limit only.
3. *Pairs, one strength.* If the law of the stirring is left free, R0, R1, all fixed-place two-time pairs of velocity and force, and the round memory don't fix the average directional response along paths. By example: cases P and Q, laminar, exchange zero, members not round. Nothing on Gaussian stirring or turbulence.
4. *Age³.* Under the same freedom, the lopsided three-swirl average enters this response at age³, and pair averages, exchange and given pair averages of the stirring don't fix that term. By example, small there (at most 0.035 of the response).
5. *Exchange.* (4), at order dR and first order in age, for a field added independently. It fixes the source, not the memory.
6. *Trio balance.* In a steady homogeneous state without main flow, stirred by Gaussian white noise, T is fixed by pairs up to b.C4, by (3). Algebra only, no program.

**Not claimed:** outcome 2; that any version is ruled out; a size of the free parts in real turbulence. **The brief's question stays open.**
**Not checked:** stability; the single-flow construction; Kaneda's theory against the jump in 4; other nu, |k|. `r2` ran 90 s; a first, finer run was stopped as too long.

## Addendum to the lab book entry (Tiberius)
- **Corrects** "missing is the four-swirl average" and "that start is idle". Three swirls come first (age³). "Idle" was measured by a window, not by where (2) holds.
- **Reasoning.** Any frozen field is a steady solution under its own force. Uneven directions against uneven amplitudes: same pairs, <uuuu> lopsided by s against 2s. Weights odd in u: same pairs, other <uuu>. Trio balance: nu (k²+p²+q²) T = sigma(R) + b.C4.
- **Outcome.** `HINT`. Pairs don't fix the directional response if the stirring's law is free, with one strength too. With Gaussian stirring they fix it in principle, and no closed way to compute it is known here. Question open.
- **Broke on.** I hid the assumption "strength varies" in the word "mixture".
- **Taught.** Write the law of the stirring beside every "same pairs". A fresh independent field gives an exact first-order test of a closure's source, and of whether its loss jumps.
