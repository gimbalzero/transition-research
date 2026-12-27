# JUDGE REPORT, mode DERIVATION: `push/candidate/page.md` at 99d6925e (Irmtraud, 27 December 2026)

**VERDICT: SOUND WITH LIMITS as a hint; NOT ready to freeze or to program.** (4) to (8) are right at second order between walls: real particles agree to 5e-8 to 5e-7. The page isn't yet one equation: with full answers inside, a wall statement is wrong and (8) can be read in two ways. It also misses a third weak point: **with steady partners the answer doesn't die when the nudge has died.**

## Rulings
**1. (4) to (8), linear answers inside: SOUND.** `paths.py` moves real particles in U + eps u, nudged plus and minus, and takes the second-order part from eps = 0, .02, .04. Nothing is expanded there. Against it: (5), typed from the page and integrated. Made-up flows, viscosity, no slip.

| Case | miss | without h | S | Z | D | F |
|---|---|---|---|---|---|---|
| a: curved U, 14 / 20 modes | 5e-8 / 5e-7 | .53 / .15 | .19 / .28 | .27 / .46 | .13 / .30 | .58 / .68 |
| b: other U, waves, viscosity | 8e-8 | .38 | .52 | .48 | .41 | .40 |
| c: no mean flow | 3e-7 | .72 | .70 | .27 | .59 | .50 |

Left out alone in case a: both U'' terms .9%, last part of Z 24%. All stand. Their own check replays (5e-7).

**2. Weakest point: CONFIRMED [limits].**
- *Growth:* right by hand: U'²<vv>t⁴/4 while partners last, then (2/3)U'²<vv>T t³, T their memory time.
- *No sign:* for the spread along the stream B[D] = A L - L A, A = P(-k_x²<eta_x²>/2)P. Its energy-changing part sums to zero: it always feeds some motions while damping others. Made-up case, age 8: -63 to +63 with lasting partners, -9.6 to +9.6 with forgetting ones. Whether lasting growth follows isn't settled (it moved with the modes).
- *Late age:* the rate is meaningless once k_x eta_x is about 1. There (`late.py`, age 6, eps .2) the second-order change is 2.4 times the linear answer, while the real reading stayed at .95 to 1.18 of it in size.
- *Whose fault:* the three together. In a uniform gradient the same wander, read and labelled alike, cancels. Between walls averages vary with height and it doesn't; the truncation then turns a bounded phase into powers of age.
- *What in the page's list removes it:* only "fixed places" in (c), where eta, D, F and the slip are absent; known price, carrying counts as forgetting. The later label isn't derived: open. (b) gives age³ for age⁴ at most. (a), (d), (e), (g) don't touch it. The cap, (f), bounds the answer, not the rate.

**2b. NEW: a part of the answer never fades [limits].** The nudge moves a path to another height for good, where the mean drift V = <(eta.grad)u> differs. By hand, k_x = 0: when g has died the reading tends to P(eta'_y dV/dy), not to zero. With steadily kicked partners, linear answers, no cap (`steady.py`):

| Age | 2 | 4 | 6 | 8 |
|---|---|---|---|---|
| linear answer, k_x = 0 | .24 | .068 | .021 | .006 |
| second-order part, k_x = 0 / 1 | .17 / .22 | .21 / .18 | .24 / .21 | .26 / .22 |

A real particle forgets its height in the end; the truncated one doesn't. In the box this part is zero. The cap doesn't forbid it. So for trios that don't vary along the stream the time integral in (3) may have no end.

**3. Slip: RIGHT for linear answers; consequences INCOMPLETE [decides].** X vanishes at the wall, P X doesn't (.02 to .14, `slip.py`): P takes away a pressure gradient with a part along the wall.
- *Wrong with full answers:* "hence eta = eta' = 0". v1, C and eta then contain G, which slips. Only the wall-normal part vanishes.
- *L P X isn't defined* for a slipping field. Read weakly, (5) gives the slipping reading; read as a plain derivative with no slip imposed, another answer.
- *The cap is never idle at a wall:* R_uu(0,0) = 0, so M E M <= R stops the survivors' slip at every age. Not on the page.
- *R and -<uv>:* no slip and y³ hold if the exchange stays bounded and smooth at the wall: an argument, not a proof.
- *Force:* "no longer starts as y² for sure" is right. The cap restores it for legs G R; in the source some legs are G on a force, and those stay open.

**4. Complete? NO [decides].** Gaps:
1. L, Λ and eta for slipping fields.
2. sigma and T's index order are only pointed to (1c writes k + p + q = 0, here k = p + q).
3. M where R or E is singular.
4. The cap "at every moment" in a steady solve; its small-step limit.
5. The last age, if the answer doesn't fade.
6. J holds for steady U only; U(±1) = 0 isn't written.
7. The wave sum: both signs, measure, wave (0,0).
8. Which solution counts.

Choices (a) to (g) are stated and taken: fine.

**5. The two sentences: NOT ENOUGH [limits].** Also to be stated: (i) a two-time average is answer times earlier average; (ii) trios start as strangers, and their memory is the product of three single ones; (iii) the second-order rate is used at all ages; (iv) answers are read on paths, labelled by the mean flow, made free of divergence; (v) the cap measures in energy, each wave and birth alone; (vi) steady, symmetric, not the laminar solution. **No tuned number found.** The last age becomes a hidden one if the memory doesn't end.

**6. Count: orders RIGHT; "9 to 11 / 23 to 29" fair only as a count of sums for ten rounds [limits].** The same log gives 19 to 25 / 50 to 63 for 22 rounds; the page doesn't say so. New sums, 8 points and ten rounds are untested, and by 2 and 2b 24 ages may not do.

**7. Section 4: all four hold, by hand.** *Laminar:* at Re_tau 180 its centre speed, Re_tau²/2 = 16200, is above the known linear limit 5772, so "swirls die wherever linear motion decays" doesn't cover every wave there. *No shear, two dimensions:* for R >= 0 and any T, slip or not. *High speed:* wall units and uniform slip hold, the latter with full answers too; the ln Re_tau drift is a guess, as said.

**8. Tests.**
- *Test 1 can stop the form for the made-up R used, not "the candidate as a steady equation".* "No less than at the doubling before" lets a slow drift pass. I would accept: ages in partner lifetimes, two nets, three states R; pass only if Y changes by at most 5% at the last doubling **and** at most half as much as before, and half the step moves that by under a third. Print k_x = 0 trios apart, the largest k_x eta_x, and Y without cap.
- *Test 2 can kill.* I would accept: below zero at both steps, times within 5%, over three times the step change, every cap certified.
- *Test 3 can't yet:* the page gives no line. It must exceed the sampling error, with 1c on the same draws.

**Section 6.** *Limit on the exchange:* conserves as said, but nearly empty motions are always there between walls, so one factor per wave may stop nearly all exchange. *One memory per trio:* fairly described; positivity in shear and cost stay open.

## Corrections in exact words
- Line 1: "It can be written on one page except for: L on fields that slip, the cap at empty motions and for small steps, the last age, and which solution counts."
- Line 3, add: "With steady partners the answer also keeps a part that doesn't fade, because the nudged path ends at another height."
- Walls: "With linear answers eta = eta' = 0 on the walls. With full answers only their wall-normal parts vanish."
- D: "At every moment it feeds some motions as it damps others; in our list only reading at fixed places is known to remove it."
- Cheaper road, add: "for 22 rounds 19 to 25 and 50 to 63".

## May be said (widest)
"Between plane walls, with a curved mean flow, viscosity and no slip, the page's kernel is the exact second-order rate of an answer read on nudged paths; two hands agree, one by following real particles. Walls add the spread and drift of paths and the mean force on a shifted path. With full answers and a cap it is a closure without a fitted number. Its second-order rate fails at late age."

## May not be said
That (1) to (9) are a complete or unique equation, or follow from two assumptions; that G keeps no slip or the memory ends; that averages stay possible or a turbulent state exists; that a solve costs 9 to 29 core hours; that D is shown to ruin a solved flow; anything on kappa.

## Not checked
Full answers or cap inside (5) between walls; 2b with either; any solved R; sum times; literature; the older wall form's history. My runs use one partner pair; `steady.py` one step, births every .25. `verify_logs.py` can't take .txt. No closed file opened, nothing refused, repository unchanged. Programs and logs lie beside this report.
