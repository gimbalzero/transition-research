# The step of carried.md, declared for the testing desk (Marit, 30 December 2026)
Asked for by the desk (`push/desk/README.md`, branch `claude/v7-kept-and-dropped`) before any line is worked. **No equation of [carried.md](carried.md) is changed here** (its last change is commit 7cef9290); this page says what its symbols mean and how it is read. What counts: carried.md at 7cef9290 *with this page as first committed*. Where carried.md was silent I had to choose a reading; those places are marked **(chosen now)**. None was chosen by trying a row.
**State:** unproved in parts, judged sound with limits as a step to second order. It is no closure for a flow.

## 1. Symbols
All swirls real or complex amplitudes; sums over repeated trios understood.

| Symbol | Meaning |
|---|---|
| V | the courses in time of all swirls larger than the newcomer: given functions |
| u | all swirls smaller than the newcomer; r(t) = < u u^H >, the full table, ties between different swirls included |
| a | the newcomer, one swirl or one weak piece of it (section 3) |
| M, B | the true couplings: a M u is what a does to u, B(u,u) what u does to a; a B + u.(M u) a = 0 |
| L_a, f_a, Q_a | a's own linear motion in V (loss, mean gradient, and what the courses V do to it); its white stirring; the stirring's power |
| S(u;V) | everything the small swirls do without a: linear motion in V, stirring, exchange among themselves |
| < > ; <.. given a> | average over small swirls, stirring and the newcomer, V given; the same with a's course given too |
| **P** | the *small law*: dr/dt = P[r; V](t). With no swirl but u's own linear motion, P0 = L r + r L^H + 2 Q. Each newcomer that has entered adds its middle term of (6). So P is a functional of the *past* of r and of V, not of r at t alone |
| P', P'' | first and second variation of P along r(t), again with memory |
| **dr** | r with the newcomer's course and the chance push of this one draw, less r without the newcomer. Its average < dr > is what (1) calls "change of r" |
| U(t,s) | answer at t of r to a small change of r put in at s: dU/dt = P' U, U(s,s) = 1 |
| g_a(t,s) | a's answer to a nudge: dg_a/dt = L_a g_a + int Sig(t,s') g_a(s',s) ds', g_a(s,s) = 1 **(chosen now:** with the brake in it; to second order the same as without) |
| C_a(t,s) | a's two-time average: dC_a(t,s)/dt = L_a C_a + int_0^t Sig(t,s') C_a(s',s) ds' + int_0^s N(t,s') g_a(s,s')^* ds', stirring Q_a added at t = s, C_a(0,0) = a's start energy **(chosen now,** same remark) |
| "nudge", "chance excess" | a change of u u caused by a's course; the scatter of u u about r in one draw, at a = 0 |
| r r + r r | the two pairings of four small swirls at one time, given V |

(1) is not needed beside (6): it is the same change written out. **What the form gives:** r, C_a, g_a, and X = < a u_b u_c > for every trio, V given; then the same averaged over V, larger swirls one after another.

**In (6)** the last term is 1/2 P'' : [ (U M r) C_a (U M r)^H, times two histories, plus twice (U M r) g_a (U [r r + r r] B) ]. It vanishes if P is linear in r, thus as long as no newcomer has entered before.

## 2. The word
**Stated starts.** At t = 0 all swirls are independent, Gaussian, of zero mean, with any energies; stirring white, Gaussian, each swirl its own; then marched in time. A settled state is claimed only as the late end of such a march, if it exists. Not claimed: any other state.

## 3. A few swirls only
- **Order.** By size, small to large; the wave's length decides. **The largest is averaged last.** Where a case gives no sizes, or equal ones, nothing in the form picks an order: *any* order may be used, and **a failure in one order counts.**
- **First swirls.** Until a trio is complete there is only linear motion. In each trio the largest is the newcomer when it enters, the other two are its u_b, u_c.
- **One strong newcomer (chosen now).** It enters as endlessly many weak, independent, Gaussian pieces of the same wave, whose energies add up; pieces that haven't entered count among V. For the first term of (1) alone this gives the Gaussian average over its courses. *A check to second order in each newcomer's coupling is allowed, and a failure there counts.*
- **A swirl given from outside** (a ride, a swirl that nothing can change): it is a V to the end. Solve for each course, average last with the law the case gives. It never enters as a newcomer.
- **A larger swirl that is part of the net** isn't given from outside. It enters in its turn, with *both* terms of (1), so its brake and push are in.

## 4. Which rows
"By build": I expect a pass that couldn't have been a fail.

**cases.md** (I wrote these five, so I know them; I haven't worked the form on any but as said.)
| Case | Applies? |
|---|---|
| 1 | yes; the sea's swirls are given from outside. By build |
| **2** | **yes.** *One warning about the row:* the exchange is zero after averaging over *all* swirls, the larger straining one included, with its brake. For one given course of it, exchange and unequal energies are right and no fault |
| 3 | yes, as the late end of a march. Asked of the form: a's energy. It claims Gaussian pieces, so this can fail |
| 4 | yes, given from outside. By build |
| 5 | no: it tests programs with copies |

**memory.md**
| Row | Applies? |
|---|---|
| M1 | yes; by build, through (5) |
| M2 | yes; the ride is given from outside. By build |
| M3 | yes |
| M4 | yes; G(t) stands in L |
| M5 | no: for forms of every state |
| M6 | no: for forms of every state |
| M7 | yes; its start is among mine |
| M8 | no: settled forms; and the two-time average of a trio isn't given |

**carried/checks.md**
| Check | Applies? |
|---|---|
| 1 | yes, both laws; given from outside. By build |
| 2 | yes; c is given from outside. By build |
| 3 | yes; done by hand on the page for a's energy, and redone by a judge |
| 4 | yes; by build |
| 5a | yes. Not worked out by me: the sum over neighbours with a wave of finite length |
| 5b | yes, with the same q *inside* the net, not given from outside |
| 6a, 6b, 6c | yes. Not shown on the page; these can fail |
| 6d | can't be tried: fourth averages are only claimed for small swirls at one time, V given |

## 5. Known weak places
1. (4) away from equal energies, and in a straining course. 2. The same Gaussian claim at two levels in a row can't be exact. 3. The last term of (6): claim (4) stretched. 4. Averages that stay possible. 5. Nothing on walls or pressure. 6. The unknowns are functions of whole courses, so it can't be used for a flow as it stands, whatever the rows say.
