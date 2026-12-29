# Lines, second version: the examiner of memory (Oddny, 29 December 2026)
**GATE: PASS WITH CHANGES (Alfdis, [report](../../judge/v9_examiner_of_memory_gate_2.md)). Its four conditions and the rest are met below; section 9 lists each with its reason. No program was written before this.**
It answers [the first gate](../../judge/v9_examiner_of_memory_gate.md) point by point (section 8). 10 core hours. Record: [memory_record.md](memory_record.md).

**Question.** On small nets of real waves, *given the true energies*, does each trio of the pair closure hand over the energy that it hands over in truth, and for which kind of trio not?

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

**Why this is memory.** In both, Pi_t = (what the energies push) x (how long the trio keeps the push). The push depends on equal-time averages of pairs alone, and these are the same by construction. *So the energies' push cancels, and rho compares how the push is kept and used.* **It isn't a memory time:** it also holds the exact flow's foursomes, three terms of the push that nearly cancel and need not share one memory, the way the energies are held (section 3), and it leaves out what lies across. *Called "rho" in every report, never "memory".*
**With it, always:** chi_t, the length of the part of Pi_t^closure across Pi_t^exact over |Pi_t^exact|, so that a wrong *share* among the legs isn't hidden; it enters the verdicts. **Shown beside:** and the closure on its own feet (given the stirring instead of the energies) with its energies.
*|Pi_t| is the length of the three numbers. The exact value used is the mean of the two rulers at the last rung.*
**A trio counts** only if its |Pi_t^exact| is at least 5% of the largest in its net. Those left out are listed.

## 3. The closure
Direct-interaction equations of (1) on this net, steady, full two-by-two matrices, whole memory, nothing carried taken out, no path followed:

    dG/dt = -nu G + Int_0^t K(s) G(t-s) ds,        K = sum B B' G C (each partner answers),
    C(w) = G(w) [ Q + D(w) ] G(w)^H,               D = sum B B* C C,

with C(k, t=0) the exact one. **Nothing in the equations says how to hold it there,** so it is done in two ways, and a verdict must survive both:
- *way W:* Q(k) a constant matrix, made-up white stirring, fixed by C(k,0);
- *way A:* C(k,t) = G(k,t) C(k,0) for t > 0, no stirring made up: the answer to a nudge carries the average, as it does in rest and in Kraichnan's pair theories where nothing is stirred. Only the equation for G is solved.
Given true stirring instead, Q = 2 nu F. *It is one closure among several* (reading answers at fixed places is a choice; it is the one whose equations need no more than this net). **The result speaks for it alone, not for Kaneda's form or version 2.2.**
**Solved by marching in time from t = 0,** so no answer can come before its nudge; also asked: G decays to under 1e-3 within the range. **Starts:** no exchange; and C, G twice as long-lived. Same answer (.5%), or both are reported and the net isn't counted.
**The lowest eigenvalue of Q is reported for every wave, and no verdict hangs on it.** By the closure's own budget Q less the true stirring *is* the miss in transfer. For an unstirred wave a miss of any size, in any direction, makes it negative. It is called "made-up stirring below zero", nothing more.
**Numerical limits:** step halved, range doubled: rho moves by under 1%. Energy law trio by trio to 1e-3. As R goes to 0 both ways must give rho = 1: within 1% at R = .02, on one net of each shape.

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
| Ne-s, Ne-h | like-sized trios inside the S nets, equal losses | same | 6, 6 |
| Nv-s, Nv-h | the same, viscous | same | 6, 6 |

*Se against L* tells size, *Sv against Se* tells loss with the trio's size held (the other waves' losses change too). "Carrier" isn't a kind here: no net was made for it, and that is said. Mean shear: not in this plan.

*Triangles repeat:* L kinds are four triangles under three stirrings, all others two triangles under three. So a verdict needs counted trios from at least two triangles **and** at least two stirrings, and at least four in all; every report says how many triangles stand behind it.

For each kind and R, rows in this order, the first that applies, **for ways W and A each:**

| | Row |
|---|---|
| 1. too few counted trios, as above | not examined |
| 2. all rho within .9 to 1.1 and all chi under .1 | **right** |
| 3. at least three quarters with rho below .8 / above 1.25 | **hands over too little / too much** |
| 4. at least three quarters with chi above .25 | **wrong share** |
| 5. else | can't tell |

A rho below zero is reported by itself as *wrong way* and counts in row 3 as too little. **Verdict of the kind:** the row, if W and A give the same; else **"depends on how the energies are held"**, and that is the result.

## 6. What each outcome changes
All of it is about *this closure, with the energies held in these ways, along and across the exact transfer, on counted trios, on these nets.*
- *A kind hands over too little, too much or in a wrong share, both ways:* versions 2 and 7 are told kind, side and size as a **test for a form**, with the sentence that it is direct interaction at fixed places. No number here may set, choose or mend anything in a form.
- *A kind is right both ways:* said so for that kind, within 10%. **Not said:** that what the closure misses in energies "isn't memory": 10% is allowed, small trios are left out, and no row tests energies.
- *Depends on how the energies are held* for most examined kinds (more than half): this way of asking can't settle the question. Version 9 stops it, and says that a closure's trio can't be examined apart from how its pairs live in time.
- *Fewer than six of the ten kinds examined at R = 4:* strong exchange stays unexamined and is reported so. R = 2 isn't read in its place. R = 8, if reached, is shown with the same rows and changes nothing by itself.

## 7. Choices, and what forces each
Nothing forces: the shapes, the stirrings, equal losses on S, R, the 5, 3, 10, 20 and 25%, three quarters, four trios, holding equal-time averages rather than stirring (held so that the push is equal), the two ways of holding them (W, A), fixed places, two triangles and two stirrings as the least. Numerical limits: rungs, rulers, step, range. None changed after a number.
**My guess:** at R = 1 all right; at R = 4 too long for the kinds with an unstirred leg, right for the others.
**Order:** couplings; closure on one trio; random-path nets; then R = 1, 2, 4 over all nets.

## 8. The first gate's points
1 kick with two values: no kick. 2 closure: matrices, where the energies enter, starts, impossible answers: section 3. 3 nets: unique, section 1. 4 tied marks: named as groups; equal energies dropped; no copies. 5 random paths: no kick needed. 6 definitions, index set, checks, missing rows: sections 1, 4 to 6. 7 reach: section 3, last bold line, and 6.

## 9. The second gate's points, and what had been seen
**Seen before these changes, from the judge's own trial runs:** L holes 1: rho .990 to .997 at R = 1, .981 to .996 at 2, .969 to .994 at 4 in way W, 1.18 to 1.21 at R = 4 in a way like A; S holes 1 at R = 4, trio (0,2,4): .78 with .30 across; negative eigenvalues of Q in all three holes nets tried. *So the L-h kind isn't blind any more, and I expect "depends on how the energies are held" there.*
| Point | Change | Reason, from the equations |
|---|---|---|
| 1 sign of Q | no verdict from it | Q less true stirring is the transfer miss itself, by the budget |
| 2 white Q a choice | second way, verdict must survive both | nothing forces how C(k,0) is held |
| 3 reach of section 6 | rewritten; chi in the rows | rho alone is a projection |
| 4 what was seen | above | |
| 5 rows, copies | order fixed, triangles and stirrings counted, N split by loss | a repeated triangle isn't a new trio |
| 6 nudge before answer | marching in time | causal by construction |
| 7 loose ends | |Pi_t|, value used, R -> 0 control; B is the symmetric one, B(k,p,q)_abc = B(k,q,p)_acb, and X counts both orders | |

## 10. Amendment, 20:58 UTC: written after the exact side was run to rung 9 and before any closure number for the nets it concerns
**What happened.** By section 4, 20 of 54 cases of net and R are settled at rung 9 (9, 7 and 4 of 18 at R = 1, 2, 4), nearly all *holes*. *No net with uneven stirring settles,* even at R = 1: the ruler at 1 F lies far above the energies there and swings by 6% and more. So all "-s" kinds would read "not examined". Rung 10, which section 4 allows, is run for every unsettled net first and counts by section 4 as it stands.
**What is added.** For nets still unsettled, the exact transfers and equal-time averages are taken from random paths of (1), if: two time steps agree and the noise is small enough that no number of a counted trio is uncertain by more than 3% of its |Pi_t| (steps' difference and twice the standard error, each). The value is the mean of the two steps.
**Reason.** The ladder and the paths are two ways to the same exact numbers; section 4 already trusts paths as the check. Where the ladder has settled the two agree within the noise: *holes 1* on S, R = 2, one step in so far: energies .36%, transfers .3 to 1.6%. On *uneven 1*, L, R = 2, which isn't settled, they differ by 2 to 5%.
**Kept apart.** Verdicts that rest on such nets are marked *by paths* and are **pending** until a judge has ruled on this amendment. Nothing else is changed: kinds, bounds, rows, ways, triangles and stirrings stay.
**Closure numbers seen so far:** one trial, S, viscous, *holes 1*, R = 1 (settled by the ladder), against rung 8 of one ruler: rho .99, .88, .99, 1.00 in way W and 1.07, .93, 1.12, 1.12 in way A, chi .18 and .21 in the second trio; and the R = .02 control, which passes. *No net with uneven stirring but those at R = .02.*
**A slip in the plan:** I said paths give such answers badly. That holds for answers to a push; for transfers they are quick and good enough.
- *Note, before any closure ran on a path net:* the first path runs didn't print the two-by-two matrices the closure needs; all 28 were run again with the same seeds. Three (S viscous *uneven 1* at R = 1; S equal *uneven 1* at 2 and 4) had too much noise with 12000 paths and are run with 48000. Rung 10 settled six more nets: 26 of 54 stand on the ladder.
