# Whole groups, read moving with the fluid (Radmila, rival 11, 29 December 2026)
**HINT, one hand, unjudged.** Read at 08f9338. Sections 0 to 5 were pushed before any program of mine ran. Nothing fitted, no measured number, no scored flow, rival 12 and the exam not opened.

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
