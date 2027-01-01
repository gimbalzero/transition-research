> **Superseded by [equations.md](equations.md) on 1 January 2027, after Seraphine's gate. Kept as it was judged.**

# Pairs around one real streak: equations, what is ruled out, cost, lines (Vivienne, 1 January 2027)
**JUDGED 1 January 2027, before any code: cleared with conditions C1 to C9** ([report](../../../judge/purist_1_around_a_streak_gate.md)). Equations sound (but only odd heights in Ubar, and its V part isn't written out). **Fallen:** the turned shear as reason for more push, and -.10 as a prediction (the same numbers give .076, inside the give-up row). **Missed:** T0957, T1030, T1031, T0945 and ada-day/page.md section 9, a warning that this may not help. **Found by the judge:** ordinary pairs at net 8 with the longest wave held at zero don't settle: energy .18 and falling at t = 156, where the true flow holds .74. Net 8 carries no word, net 20 does. "The route is given up" isn't allowed; "this form doesn't mend the push" is.
**Paper only. No code, no run.** Asked for by Ada; the owner's "real above, average below" with one border: the longest streak is real, all else averaged *given* it. For a judge before anything is built.

## 1. Claim in words
**What pairs get wrong with a streak is that they take it for one more random swirl. Kept as the real thing it is, a bent shear that all others live in, the swirls answer it rightly even when they are averaged two by two.**

## 2. Equations
Box 3:2:1, wave numbers kx, ky(t) = ky0 - S t kx, kz = n. Streak held: a(z) = (s S/k) cos(kz), k = 1. Averages `< >` are over everything else, *given* this streak.

**The averages depend on z.** So waves of the same (kx, ky) and different n hang together. All of them make one column u(t), 3 numbers a height.

**Real part:** U(y,z) = S y + a(z) + Ubar(z), where Ubar, the mean of the waves (0,0,n) given the streak, doesn't vanish (n = 1, 2, 3 ...: the held streak makes a mean roll push and harmonics). In the held runs the wave (0,0,1) is held, so Ubar has n >= 2 only:

    (1)  d Ubar_n/dt = (lift-up - nu n^2) Ubar_n + < N_n(u,u) >                     N: the quadratic term, pressure included

**Swirls:** for each column, L(t) = linear motion in U, a matrix in the heights: shear, pressure, viscosity on the diagonal; the streak joins n to n +- 1, Ubar to n +- 2 ...:

    (2)  (L_s u)_n = - P_n [ i kx a_j u_(n-j) + e_x (i j a_j) w_(n-j) ]  summed over j = +-1       (the same with Ubar_j)

    (3)  dG(t,s)/dt = L G - int_s^t Sig(t,r) G(r,s) dr,            G(s,s) = P
    (4)  dC(t,s)/dt = L C - int_0^t Sig(t,r) C(r,s) dr + int_0^s D(t,r) G(s,r)^H dr
    (5)  Sig = - 4 B [ C_p x G_q ] B,    D = 2 B [ C_p x C_q ] B,   p + q = k in columns, all heights

These are the ordinary pairs (Kraichnan's direct interaction) *about a given flow that depends on z.* With a = 0 every matrix is diagonal in n and (3) to (5) are `ada-day/box321/pairs4`. No number enters; no border but "the streak is real".

**Read off:** energy of the others E(s); push M(s) = part of `<v'w'>` along the slope, per slope; brake g(s) from G of the column (0,0), height 1, the roll's own answer with the streak held.

### What is exact in it
- The streak's action on a swirl, to any strength: the whole of L. This is where 2.2 and ordinary pairs fail in a strong streak (Mireille's audit).
- Energy; possible averages (the same many-copy process stands behind it, with the same real streak in every copy).
- **The turned shear.** For a streak much wider than the swirls, shear plus streak is one turned shear, and pairs look the same from turned axes. So M = N *of their own* holds exactly there. Ordinary pairs' push on a random streak is one bubble, Sig_vu, and needn't obey this. **That is the reason in physics to expect more push than before.**

### What is dropped
Kicks of different pairs in step *for reasons other than the streak*; loops among the swirls (T1008). And in this first test the streak's own life: it is held.

## 3. What the record rules out
- **T0834** (streak trios exact, random signs on the rest, solved exactly): four fifths of the gap stayed. That gap was between the flow and its *twin*, 5 to 8% in stress. Pairs' shortage here is 30% in stress and 44% in push. **So T0834 says: a real streak won't bring back the last 5 to 8%. It says nothing on the larger part, between pairs and twin.** Its own page says that pairs of the rest weren't tested.
- **T1000:** one swirl held was right for two swirls of a trio and wrong for the third. Here the streak is held *by decree*; for a living streak that fault comes back.
- **Real above, average below** (mine, unjudged): averages alone give no kicks. In (4) the kicks are there, D; for a living streak they must act on it too.
- **Ordinary pairs, free, net 20:** E .80 of the true one, push .56, brake on the roll .20 for .28.
- *In print:* Farrell and Ioannou: real streamwise mean, averages for the rest, with a *given* stirring or none in place of Sig and D. Pairs about an inhomogeneous mean: Kraichnan 1964, and the project's own `pairs-between-walls`. Around a streak in z: I know of none and haven't searched.

## 4. Lines, before any code
True, held exact runs, net 20: E = .876, 1.112, 1.446 and push -.138, -.131, -.129 at s = .25, .5, .75; brake from the run now going.

| | predicted for the theory | reason |
|---|---|---|
| E | .80 of the true one at each slope | the shortage of ordinary pairs; the streak doesn't touch swirls' own trading |
| E(.75)/E(.25), true 1.65 | 1.65 +- .1 | the streak's feeding is exact in L |
| **push at s = .25** | **-.10** (.73 of the true one) | own N about -.046, times the factor 2 between push and N in the exact flow; *a guess* |

**Words, on push and energy at all three slopes, limits from two nets or steps:**
| | word |
|---|---|
| push .85 to 1.15 of the true one and E .9 to 1.1 | "a real streak mends pairs in the held flow": go on to a living streak |
| push .85 or more, E below .9 | "the answer is mended, the strength isn't": the fault left is among the swirls |
| **push .65 or less at s = .25** (ordinary pairs: bubble .074/.138 = .54) | **"a real streak doesn't mend pairs": the route is given up** |
| else | the numbers |

**Checks before reading:** s = 0 with (0,0,1) held at zero gives pairs4 with that wave taken out, to 1e-8; energy account closed; no negative energy; for one trio of columns the second order in time against exact draws; a second program by somebody else for s = .5 at net 8.

## 5. Cost (counted, not run)
| net k^2 | columns, waves | memory, past 6 at step .15 (41 rows) | partner work against ordinary pairs |
|---|---|---|---|
| 8 | 76, 281 | .3 GB | 5 times (19 if written out in heights) |
| **20** | 190, 1117 | **1.8 GB** (ordinary .3) | **5.5 times** (51) |
| 40 | 377, 3162 | 7.3 GB | 5.3 times (101) |

"5.5": summed at points in z, where a product of two averages is a plain product. Ordinary pairs took 5.4 minutes on four cores at net 20 (past 8). *My guess:* with transforms and larger matrices three times the count, so **about an hour a slope on four cores at net 20;** net 40 perhaps ten, and two processes don't fit in one machine. Written out in heights it is simpler and takes about three hours a slope at net 20. Saved progress is needed.

**A cheaper first step:** net 8, all three slopes, minutes each; but the true values must then be run at net 8 too (seconds). If the push is at .65 or less already there, net 20 isn't built. *Proposed as step one.*

## 6. Afterwards, if it holds
The streak let go: it moves by the mean force, M and g, and is kicked by D. Its chances p(s) follow, and s* from F(s*) = s*^2 (`../braking/strength_on_paper.md`). No measured number would be left. That is where a strength could come from; it is not part of this test.

**Choices, and what forces them:** the streak as the one real wave: the flow's own order (it hands the others a quarter of what they live on), *not* forced in a wide flow; pairs for the rest: nothing but that they have a process behind them; read at places moving with the mean shear: nothing, known to cost (rides); held slopes: the runs that exist.
