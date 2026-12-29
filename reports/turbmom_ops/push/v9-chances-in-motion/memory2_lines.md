# Lines, second version: the examiner of memory (Oddny, 29 December 2026)
**A plan. Nothing is programmed or run before a second, fresh gate; after that no third.** It answers [the first gate](../../judge/v9_examiner_of_memory_gate.md) point by point (section 8). 10 core hours. Record: [memory_record.md](memory_record.md).

**Question.** On small nets of real waves, *given the true energies*, does each trio of the pair closure hand over the energy that it hands over in truth? If not, its memory is wrong, and for which kind of trio?

## 1. The flow
Waves: the six edges k of a tetrahedron and their opposites -k, twelve signed waves, u(-k) = u(k)*. u(k) is a complex vector across k, kept in two fixed real directions e1(k), e2(k); **every number compared below is free of that choice.**

    du_a(k)/dt = 1/2 sum over ordered (p, q), p + q = -k, of  B_abc(k,p,q) u_b(p)* u_c(q)*  -  nu(k) u_a(k) + stirring        (1)

B: the exact Euler coupling with pressure. Stirring: white, the same in both directions, alone it would hold energy F(k) in each. *Checked first, trio by trio, to 1e-12:* energy, helicity, div B = 0.
**Shapes.** *L*, vertices (0,0,0), (4,0,0), (1,4,0), (2,1,4): wave numbers within 1.28 of each other. *S*, vertices (0,0,0), (1,0,0), (1,2,0), (0,1,3): two trios with longest over shortest 2.24 and 3.32, two with 1.48 and 1.66. No two trios are copies and no other trio closes (`memory_geo`).
**Stirring.** The six waves fall into three opposite pairs, which share no trio, and every trio has one wave of each pair. *Uneven i:* pair i at F = 3, the others 1. *Holes i:* pair i at F = 0, the others 1. i = 1, 2, 3. (All equal is left out: it settles at equal energies and hands nothing over.)
**Losses.** Viscous nu k²; on S also *equal* (nu(k) = one number).
So 6 nets on L, 12 on S: **18 nets, 72 trios.** Exchange, turned by nu alone: R = X theta* / nubar², with X = sum over ordered (p,q), a, b, c of |B|²/4, averaged over the twelve waves; theta* = sum nu F/sum nu and nubar the plain mean, both over the six waves. **R = 1, 2, 4; then 8** if hours are left.

## 2. What is compared
**Pi_t(k):** the energy per time that trio t gives to its wave k, settled. Three numbers a trio, adding to zero. One real number each, free of basis and phase.
- *Exact:* from the settled law of chances, whole ladder (all waves together), rungs raised.
- *Pair closure, given the exact equal-time averages* <u_a(k) u_b(k)*> of all six waves (two-by-two matrices). Its two-time averages C(k,t) and answers G(k,t), two-by-two too, are its own.

      rho_t = sum_k Pi_t^closure Pi_t^exact / sum_k (Pi_t^exact)² .

**Why this is memory.** In both, Pi_t = (what the energies push) x (how long the trio keeps the push). The push depends on equal-time averages of pairs alone, and these are the same by construction. *So rho is the closure's memory over the true one, as the transfer uses it.* What the exact flow does through foursomes counts as part of its true memory; that is meant.
**Shown beside it:** the part of Pi_t^closure across Pi_t^exact, so that a wrong *share* among the legs isn't hidden; and the closure on its own feet (given the stirring instead of the energies) with its energies.
**A trio counts** only if its |Pi_t^exact| is at least 5% of the largest in its net. Those left out are listed.

## 3. The closure
Direct-interaction equations of (1) on this net, steady, full two-by-two matrices, whole memory, nothing carried taken out, no path followed:

    dG/dt = -nu G + Int_0^t K(s) G(t-s) ds,        K = sum B B' G C (each partner answers),
    C(w) = G(w) [ Q + D(w) ] G(w)^H,               D = sum B B* C C,

with the constant matrix Q(k) fixed so that C(k, t=0) is the exact one. Given true stirring instead, Q = 2 nu F. *It is one closure among several* (reading answers at fixed places is a choice; it is the one whose equations need no more than this net). **The result speaks for it alone, not for Kaneda's form or version 2.2.**
**Starts:** no exchange; and C, G twice as long-lived. Same answer (.5%) or both are reported and the net isn't counted. **If a C(k,w) comes out negative anywhere beyond rounding, the closure can't hold the true energies there:** the net isn't given a rho; it is listed as *impossible* and counts as such in section 5.
**Numerical limits:** step halved, range doubled: rho moves by under 1%. Energy law trio by trio to 1e-3.

## 4. When the exact side counts
Every Pi_t(k) that belongs to a counted trio moves by under 3% of that trio's |Pi_t| from rung M - 2 to M and M - 1 to M, on both rulers (.6 and 1 times the largest F), and the rulers agree within 3%. Rungs to 9, to 10 if it fits. Not settled: not compared, and listed.
**Independent check,** by random paths of (1), no kick needed: *holes 1* on S, viscous, and *uneven 1* on L, R = 2: energies within 1%, each counted Pi_t within 3%.

## 5. Kinds and verdicts
Marks that come together are named together. Each kind is a group of trios as the nets make them:

| Kind | Trios | Stirred legs | Trios at each R |
|---|---|---|---|
| L-s, L-h | like-sized in a like-sized net | all three / one unstirred | 12, 12 |
| Se-s, Se-h | long, equal losses | same two | 6, 6 |
| Sv-s, Sv-h | long **and** with uneven losses (5 and 11 to 1); not to be parted here | same | 6, 6 |
| N-s, N-h | like-sized trios inside the S nets, both losses pooled | same | 12, 12 |

*Se against L* tells size, *Sv against Se* tells loss with size held. "Carrier" isn't a kind here: no net was made for it, and that is said. Mean shear: not in this plan.

For each kind and R, if at least 4 of its trios count:

| | Verdict |
|---|---|
| all rho within .9 to 1.1 | **right** |
| at least three quarters below .8, or at least three quarters above 1.25 | **wrong:** too short, too long |
| at least half of its nets *impossible* | **can't hold the true energies** |
| else | can't tell |
| fewer than 4 trios count | not examined |

## 6. What each outcome changes
- *Any kind wrong or impossible:* versions 2 and 7 are told the kind, side and size as a **test for a form**. No number here may set, choose or mend anything in one.
- *All kinds examined at an R are right, and at least six of eight are examined:* "at the true energies this closure's trios have the right memory on small nets up to that R". Then what it gets wrong in energies there isn't memory, and version 9 doesn't examine this closure further on nets of this size.
- *Mixed, right and can't tell:* the kinds that are right are named, no more; no second set of nets.
- *Fewer than six kinds examined at R = 4:* strong exchange stays unexamined and is reported so. R = 2 isn't read in its place.

## 7. Choices, and what forces each
Nothing forces: the shapes, the stirrings, equal losses on S, R, the 5, 3, 10, 20 and 25%, three quarters, four trios, holding equal-time averages rather than stirring (held so that the push is equal; this is what makes the ratio a memory), fixed places. Numerical limits: rungs, rulers, step, range. None changed after a number.
**My guess:** at R = 1 all right; at R = 4 too long for the kinds with an unstirred leg, right for the others.
**Order:** couplings; closure on one trio; random-path nets; then R = 1, 2, 4 over all nets.

## 8. The first gate's points
1 kick with two values: no kick. 2 closure: matrices, where the energies enter, starts, impossible answers: section 3. 3 nets: unique, section 1. 4 tied marks: named as groups; equal energies dropped; no copies. 5 random paths: no kick needed. 6 definitions, index set, checks, missing rows: sections 1, 4 to 6. 7 reach: section 3, last bold line, and 6.
