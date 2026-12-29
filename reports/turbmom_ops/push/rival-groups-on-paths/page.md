# Whole groups, read moving with the fluid (Radmila, rival 11, 29 December 2026)
**JUDGED: sound with limits** ([report](../../judge/push_rival_groups_on_paths_derivation.md)): form W is out. Not upheld: line 1 ("doesn't end it"), line 6, F4 as a rule for ordinary flow; one of the two marched failures hangs on how strong the sea is taken.  
**HINT, one hand, unjudged.** Read at 08f9338. Sections 0 to 4 and the lines of 5 were pushed before any program of mine ran (6833ec7) and are unchanged; two lines in section 5 were added later and say so. Nothing fitted, no measured number, no scored flow, rival 12 and the exam not opened.

**In seven lines**
1. **No, not in any form I could write.** Straining and pulling paths apart *spreads* a foursome's memory over other foursomes. It doesn't end it.
2. *Built from its members' memories on paths:* out by hand. A slow common **turn** does on paths what a common ride does at fixed places.
3. *Turned with the fluid too:* the length of a memory then hangs on the frame. One frame exists, on every net, in which a swirl's memory never ends.
4. *The whole group carried and turned by a sea of partners* (form W): right at weak exchange, no foursome need have a chosen lifetime, but **it fails the strong-exchange check, the first in the brief's order that fails:** negative energies in 2 of 100 marched and 4 of 120 settled nets. Leaving fives out fails in 47 and 10 of the same nets.
5. It also fails the ride (check 2): an *empty* ride mode moves T by 9 to 19%. My section 3 was wrong there.
6. **Why both:** carrying alone keeps the group's energy but lets it push a ride; adding the strain mends the ride but feeds the group from nothing. Only a partner that *answers* gives both, and that is the full five.
7. A whole function is left over: how long a partner stays with the group. I don't fill it in. Both of its ends fail on the same six nets.

## 0. The gap
What ends the memory of a foursome, beyond its own four losses. The exact equations of route 9, kept here as they are:

    0 = L_3 T  + S     + V k4         S = 2 V R R on each leg                                   (1)
    0 = L_4 k4 + P_4 T + V k5         P_4: a leg splits, one part pairs off (R) with another leg (2)

u_a: swirl amplitudes; du_a/dt = L_ab u_b + A_ajk u_j u_k + white stirring, A symmetric in j, k and u.A(u,u) = 0. R, T, k4, k5: connected averages of 2, 3, 4, 5 swirls at one time. L_m: L on each of m legs. **V k5 is the gap.** Exchange strength c multiplies A.

## 1. What "moving with the fluid" means
**In a fluid.** X(a,t|s): where the fluid marked a at time s is at t. A swirl is *read on paths* as u(X(a,t|s),t), with labels a.

**On a made-up net there are no paths.** But the action of one swirl w on another, M_w f = 2 A(w,f), splits in one way only into a part that keeps f's energy and a part that doesn't:

    M_w = K_w + E_w,   (K_w)_ak = (A_ajk - A_kja) w_j  (skew),   (E_w)_ak = -A_jak w_j  (symmetric)   (3)

In a fluid, with P the part free of divergence, omega the vorticity of w and s its strain:

    K_w f = -P[ (w.grad) f + 1/2 omega x f ]   carried and turned;     E_w f = -P[ s f ]   strained     (4)

So on a net "moving with the fluid" can mean K_w, and "strained" E_w. No basis enters but the energy. Walls: K_w is skew as soon as w doesn't cross them, so (3), (4) hold there, and a path that changes height is only a move to another motion.

**Reading a whole group on one shared path changes nothing** (known for trios, `push_reading_memory`): the map keeps volume, so the integral over space of f1 f2 f3 f4 is the same number in places and in labels. Paths can therefore help in two ways only: through *open parts* (single swirls, couples, threes) read on paths, or through *how* a whole group is carried and strained.

## 2. By hand: four exact facts
**F1. A slow common turn is to paths what a uniform ride is to places.** Take plane motion (a solution of the 3-D equations too). If u(x,t) solves them, so does v = Q u(Q^T x,t) + W J x, Q the turn by the angle W t: Coriolis and centrifugal forces are gradients there. Swirls read on paths turn with Q; averages at one time of a closed group, in a state alike in all directions of the plane, stay exactly as they are. Give W a Gaussian strength of variance W²:

    single swirl's velocity read on paths:  C(t) -> C(t) exp(-W² t²/2),     closed group at one time: unchanged    (5)

By route 9's argument (let W grow; every input dies in the integral sense, the group must not change): **no rule continuous at zero can build a closed group's memory from its members' velocities read on paths.** Paths move the trouble from the ride to the turn; they don't remove it.
*Not covered:* scalar parts of couples (u1.u2 on one path doesn't turn), rules that divide, readings that turn too.

**F2. Reading turned as well: which turn?** A frame dO/dt = lam K[u] O can be written for any number lam. But K[u]u = 3/2 A(u,u), since A_ajk u_j u_k = -2 A_kja u_j u_k. So in full, on every net and in a fluid without viscosity,

    du/dt = (2/3) K[u] u                                                                         (6)

and in the frame lam = 2/3 a swirl's memory **never ends**. In 2-D the vorticity read on paths does the same (Kelvin). Ride and solid turn demand lam = 1 for slow partners; for partners of like size nothing in F1 speaks. The length of an open memory on paths is thus set by the frame.

**F3. A common strain acts on the group, not on its legs.** A slow partner of strain s and turn W, 2-D, no viscosity, all directions alike:
- *One leg on paths:* C = 1 - (W² + s²) t²/2. For homogeneous slow swirls <W²> = <s²>: **half of the loss counted on paths is mere turning.**
- *Whole group:* the legs feel the same strain, so the terms leg i with leg j are as large as i with i. A foursome (k,-k,k,-k) has <|u|^4> growing as **cosh(2 s t)**, and as the average of that over s. The strain that pulls its paths apart feeds it.

**F4. A state no carrying can change.** Many smooth-cored vortices of equal shape, thrown at random over the plane with strengths g, density n. Volume in the space of their places is kept, so this law stays the same for ever under its own full motion, however strongly paths are strained. Its connected averages of vorticity are k_m = n <g^m> times the cores, for every closed group: **trios and foursomes hang together for ever.** Each single foursome forgets, and the others hand back exactly as much. So a loss per foursome, whatever it is read from, is wrong here unless what is handed over comes with it.
*The same on any net without losses:* the spread of the total energy is kept, so from a Gaussian start

    sum_ab k4_aabb(t) + 2 sum_ab R_ab(t)² = const                                                  (7)

Q0 keeps (7), since V k5 has no such trace. A loss number per foursome breaks it.

**What follows.** Straining and pulling apart *spreads* a foursome's memory over other foursomes. It ends nothing by itself; own losses (viscosity) end it.

## 3. Three cases by hand, for the forms these facts leave
**Form G**, legs on paths: a foursome's memory = product of its members' memories on paths. **Form W**, the whole group carried: V k5 is replaced by the action of a sea of partners on all four legs at once,

    k4(t) = int ds < Lam_4(t,s) > P_4 T(s),    dLam/dt = (L + c K_w) Lam on each leg, w Gaussian with <w w> = R    (8)

**Form WE:** (8) with the full action K_w + E_w.

| Case | G | W | WE |
|---|---|---|---|
| **One strongly damped member**, loss n | own loss exact; dies at n | the same; a member that forks into the damped swirl loses c²w²/n, a trifle. Route 9's fault isn't here | as W |
| **All slaved** | 1/(sum of own losses) at leading order, right | same | same |
| **Slow ride, not uniform** | **fails (F1, F3):** counts the turn; misses leg-with-leg strain, as large as what it keeps | ride and turn right in each draw; **the stretching is missing** | right for given slow partners, but a foursome then grows as the average of cosh(2 s t) and nobody pays: (7) breaks |

**So G is out by hand**, and with it every number per leg or per group. W and WE each fail half of the third case: *the strain can't be kept without the partner's answer, and the partner's answer is the five itself.*

## 4. Form W: what is assumed, what is left over
In words, and it could be wrong: *what five swirls share acts back on four only by carrying and turning them together, as strangers would.*

| Choice | Forced by |
|---|---|
| all four legs, one draw of w | ride, turn, (7) |
| K_w without E_w | (7), the group's own energy; **costs the strain** |
| all births P_4, own losses L_4 | exact |
| Gaussian w with <w w> = R | **nothing** beyond pair averages: assumption |
| **how long a partner stays with the group, <w(t) w(s)>** | **nothing: a whole function is left over** |
| which settled answer: followed up from weak exchange | **nothing** |

*Why the function can't be supplied from inside:* a partner seen from the group is an open part. On paths F1 excludes every continuous rule from fixed axes, F2 makes its length hang on the frame. Closed groups that hold it (four, partner, partner) are sixes: the ladder. **I don't fill it in.** Two ends need no number: the partner is gone at once (W0: that is Q0, out already) and it stays for ever (**Winf**). Neither is proposed as true; they show whether the kind can pass at all.

## 5. Lines, fixed before any run
Programs: coupling tables and Q0 from `rival-two-accounts/` (`acc`, `nets`, `exact`), nets of its judge (`a3`).

**Check 1, weak exchange.** Three nets with a trio of zero push. T of Winf less the exact series through c³ must fall as c^4.5 or faster between c = .025 and .05. Control: births over the source trio's losses, must fall as c^3.5 or slower.

**Check S, strong exchange, Winf.** 120 settled nets of six (60 all stirred, c = .5, 1, 2, 5; 60 with three unstirred, c = .2, .5, 1, 2) and 100 marched from strangers without losses (ln spread 1 and 1.5, fifty each, to t = 12). Negative counts if below -1e-4 (settled) or -1e-3 (marched) of the largest, for two sets of draws of w (settled) or two steps, .05 and .025, times within 5% (marched), and if draws of the exact flow stay positive there. **One such net puts Winf out.** "No answer" is counted apart. Control: Q0 on the same nets must fail. (7) is watched in the march: kept to the step's error; control, a loss number per foursome, off by over 10%.

**Check P, real waves and paths** (F1 to F4 by program, 2-D):
- *P1:* small swirls (k 8 to 12) carried by steady slow ones (q = 1), true paths. Loss at small age, read turned over read in fixed axes: .50 +- .05. Vorticity on paths: loss below a tenth of the velocity's.
- *P2:* the vortices of F4, full motion: k4 of closed foursomes at late time equals the start's within 3 sampling errors, while the same foursome's two-time average has fallen below a third.

**Gap G, added after check 1 had passed and while S was running (partial logs seen: no failure of Winf yet), before any run of it: how much does the left-over function move the answer?** Partner redrawn at random moments, rate nu; nu = 0 is Winf, nu = infinity is W0. Settled, 12 nets (six of each kind of S), c = 1 (stirred) and .5 (unstirred), nu = 0, .3, 1, 3, 10, infinity times c sqrt(mean energy). Line: the function *matters* if any energy, or the exchange summed in size, moves by over 5% between nu = 0 and nu = 3 in more than half of the nets. Draws of the exact flow stand beside. **No value of nu is picked, whatever comes out:** picking one would be tuning.

**Check 2, ride. Added by hand while S was running, before any run of it; it corrects my section 3.** "Ride and turn right in each draw" is too kind to W. Let r be a uniform ride. Nothing pushes it: (M_w)_rk = 0. But by (3) (K_w)_rk = -A_kjr w_j, not zero, and E_w holds the opposite. **So carrying and turning alone hand a member over to the ride and back,** a loss of size (k.e_r)² <w_k²> for *each* ride mode in the list, with or without energy in it. Splitting one ride into three parts then triples it, and an empty mode counts. *Line:* 2-D waves of `nets.waves`, given energies, exchange at which T is moved by over 20% from weak; T with no ride against ride energies 0, 1, 16 times the swirls' and 1, 2, 3 parts: **out if T moves by more than 1% anywhere.** Beside it Q0 (W0), which must not move by 1e-8.

The rest of the brief's checks only if S passes. **I expect** check 1 and P to pass. For S I don't know; I lean to a failure, less often than Q0.

## 6. Results, in the brief's order

| Check | Winf | Control or neighbour |
|---|---|---|
| Three cases by hand | first two right; slow uneven ride: stretching missing | G: turn counted; WE: grows |
| **1.** weak exchange, trio of zero push included | **passes:** miss falls as c^5.00 on three nets | source trio's losses: c^3.00 |
| **S.** marched, 100 nets | **fails: 2** (0 of 50 at ln spread 1, 2 of 50 at 1.5) | Q0: 47 (18 and 29) |
| **S.** settled, all stirred, 60 | 0 | Q0: 1 |
| **S.** settled, three unstirred, 60 | **fails: 4;** no answer in 1 net at c = 1, 3 at c = 2 | Q0: 9; no answer in 2 at c = 2 |
| (7), spread of the total energy | kept: off by 3.5e-4, 8.9e-5 at two steps | loss number per foursome: 18% |
| **2.** uniform ride | **fails:** empty mode 9%, in three parts 19%; ride of 16 times the energy 11% | Q0: 2e-14 or less; one set of 32 draws of w |
| 3, 4, kill test, cost | not run: two checks had failed | |

*The marched failures are the form's own* (`sm2`), net 73 and net 85:

| least energy over largest, by t = 2.4 | step .05 | .025 | .0125 | other draws of w | exact, same time |
|---|---|---|---|---|---|
| 73 | -.0565 | -.0575 | -.0578 | -.0597 | stays above 0 |
| 85 | below -.2 in all | | | | the same swirl holds 2.0 |

- *What happens:* one swirl starts with 84 and 89% of all energy. The form drains it to nothing at its first swing; in the exact flow of net 85 it slows down and keeps 2.0 of 5.4. Q0 goes negative there at the same moment. So what is missing there isn't the time a partner stays, but the partner's answer.
- *The settled ones* are small: -1.1e-4 to -2.0e-3 of the largest; three are clear, net 67 lies at the line (-1.1e-4 and -1.3e-4 for two sets of draws, line -1e-4). Exact energies there are positive by many errors.
- The form needs positive energies to draw its sea. Past the crossing the program sets the strength of an impossible swirl to zero: a clip, so nothing after a crossing is quoted as an answer, the course to t = 2.4 above included.

**P, real waves and paths.**
- *P1 passes.* Slow vorticity of rms 1, loss at small age over (vorticity²/4) t²: on paths in fixed axes 1.02 and 1.05 +- .05 (by hand 1), turned with half the slow vorticity .54 and .57 (by hand .5), turned over fixed .53 and .54 (line .50 +- .05), vorticity on paths .011 and .013 (line: a tenth), at fixed places 82 to 90.
- *P2 passes, after a wrong step.* With steps .1 and .05 k4 rose by up to 9 errors. The vortices cross a core in about .1, so the steps were far too long. At .025 and .0125 all k3 and k4 stay at n<g^m> within 2.1 errors to t = 2 (paths moved 4.4, cores .3), while a single group's memory has fallen to .03 to .31. Both sets are in the log. *The shorter steps came after seeing the misses;* the reason is that the exact statement holds for exact motion only.

**G, the left-over function matters by the line:** 8 of 12 settled nets move by over 5% between nu = 0 and 3; from nu = 0 to infinity single energies move by 10 to 96%. On most of these nets the exact energies lie nearer the end where partners stay long. **That is no reason to choose it** (rule 11), and that end fails check S.

## 7. Which demand fails, and exactly why
**Ends of memory read on paths, one by one**

| A foursome's memory read as | fails | because |
|---|---|---|
| product, or any continuous rule, of members' velocities on paths | slow uneven ride | a common turn isn't forgetting (F1); half of the loss from slow partners in 2-D |
| the same, turned with the fluid | nothing forces it; F3, F4 | legs feel one strain together; a loss number breaks (7) and the unchangeable state |
| vorticity on paths, 2-D | ends only by viscosity | Kelvin |
| whole, on one shared path | nothing new | same number as at fixed places |
| whole, carried and turned (W) | possible averages, ride | no answer from the partner |
| whole, strained as well (WE; by hand only) | end of memory, (7) | the strain feeds the group and nobody pays |

**Can W be mended from the equations?** The ride asks for (N_w)_rk = 0, the group's energy for a skew N_w. Striking the ride from the list of members meets both for an exactly uniform ride, but a very slow wave q would still be handed members at full size, so the answer jumps as q leaves zero; fading it out by size is a chosen function. The full action needs the partner's answer. That is (3) of route 9, fives in full, which the record finds worse, not better, at strong exchange. **I stop here.**

**The brief's question had two readings.** "A group forgets as its members' paths are strained and pulled apart" is right for one marked foursome (P2: mostly gone within one crossing of the box) and wrong for the average (P2: unmoved). An equation for averages needs the second. *I'd word the gap differently:* not "what ends a foursome's memory" but "how do foursomes share it out so that no energy goes negative".

**Kept, for whoever goes on**
- (3): one split of any swirl's action on another into ride-and-turn and strain, on nets, waves and between walls, without a basis or a number.
- (7) as an exact demand: *a loss number per foursome is wrong on any net without losses.* It costs one line to check.
- F4 as an exact demand: thrown vortices keep all connected averages.
- Carrying the whole foursome, with no lifetime put in, removes 51 of Q0's 57 failures. Why it isn't all of them is the partner's answer; that is an argument, not shown.

## 8. Choices, costs, not checked
*Choices beyond section 4:* the clip at zero energy; births see the sea at the strength it had when they were born; which settled answer. *Memory kept:* the foursome's whole own motion and all births. *Given up:* the partner's answer, and its own life.
*Cost:* not counted afresh, since the form is out. It holds every foursome (record: 6e11 at Re_tau 180, `foursomes/`) once per draw of w: out of reach on that count.
*Programs reused:* coupling tables, Q0, moment series and exact draws of `rival-two-accounts/` (`acc`, `nets`, `exact`); settled nets drawn as its judge did, new seeds. *Program checks* (`t0`, `t1`): sea off = committed set to 8 digits; marched into the settled answer to 5 digits; nu = 0 and infinity = Winf and Q0.
**Not checked:** a second hand; WE and G by program on nets; W marched with a partner of finite stay; F1 with programs beyond slow partners (P1); F1 in 3-D, where a turn does act on small swirls through the Coriolis force, so F1 binds a rule only because plane motion is also a motion in space; scalar parts of couples on paths; rules that divide; walls by program; whether F1 to F4 are in print (no search made; the split (3) resembles the corotating rates of rheology, from memory). For the marched nets that stayed positive only one step was run (.05); the exact draws have one step (.01). `verify_logs.py` can't take .txt.
**Slips of mine:** section 3 on the ride (named in 5); P2's first steps; one letter clash in `gap`; P1 first ran without both signs of the slow flow and showed a false term linear in it. Nothing refused, no closed file opened.

**Files:** `w` (form), `t0`, `t1` (program checks), `c1`, `sm`, `sm2`, `ss`, `c2`, `p1`, `p2`, `gap`; logs beside them. Strip `.txt`, put them beside `rival-two-accounts`' `acc`, `nets`, `exact`.

---
## Lab book entry
### Whole groups, read moving with the fluid (Radmila, 29 December 2026)
**Question.** Does a foursome's memory end because its members' paths are strained and pulled apart, with no cap and no number?
**Reasoning.** 2A(w,f) = K_w f + E_w f, K skew (carried, turned by half the vorticity), E symmetric (strain). (a) A solid turn in plane motion multiplies a velocity's memory on paths by exp(-W²t²/2) and leaves closed groups alone, so no continuous rule from members on paths. (b) K[u]u = 3/2 A(u,u), so du/dt = 2/3 K[u]u: a frame in which a swirl never forgets. (c) Vortices thrown at random keep every connected average for ever; on any net without losses sum k4_aabb + 2 sum R² is constant. (d) What is left: the whole foursome carried by a random sea, k4 = int <Lam_4> P_4 T, dLam/dt = (L + cK_w)Lam.
**Outcome.** HINT, one hand. (d) is right at weak exchange and fails at strong exchange: negative in 2 of 100 marched and 4 of 120 settled nets (47 and 10 without fives). It also notices an empty ride mode, by 9 to 19%.
**What broke.** "Pulling paths apart makes a group forget": true of one marked group, false of the average. "Carrying and turning alone can stand for what fives do": the partner has to answer.
**What it taught.** (1) Paths move the trouble from the ride to the turn. (2) A loss number per foursome breaks an exact law on every net without losses. (3) Energy kept needs carrying without strain, a harmless ride needs both: a partner that doesn't answer can't give the two together. (4) A made-up net does have a "moving with the fluid": the skew part of one swirl's action on another.
