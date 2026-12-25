GROWER REPORT  idea=strangers (the missing part of the restricted model)  commit=c75e53c
Rosalind, 2026-12-25. Paper only, screen-grade, unjudged. No slope, box or weak-shear number was computed. Checks: `check.py`, `check.log`.

# Core
**A motion that the mean flow does not tilt lives long and acts as itself. Motions that the mean flow tilts act on each other almost as strangers would:
the give and take must be there, but which wave met which does not matter for the mean flow.**
Picture: streaks are the road, waves are the traffic. The restricted model gives every car its own private road budget. In truth they pay each other.
- Given up: the lasting acquaintance (phase memory) between tilted waves. Carried: whole streaks, whole waves, their pressure, their energy.
- True in nature if: shuffling the wave-wave partners leaves the mean flow nearly alone, while deleting the exchange changes it a lot.

**Notation.** K = kept motion, mean included. u = waves. A[K]u = -P(K.grad u + u.grad K) + nu Lap u, plus Coriolis if the frame turns. P = pressure with the walls' no-flow condition.
B(a,b) = -P(a.grad b + b.grad a)/2. P_K, P_W = the kept part and the rest. The restricted model is Navier-Stokes without N = P_W B(u,u).

# What the exact equations say about the dropped action N
| | Exact statement | Does it fix N? |
|---|---|---|
| Energy | N gives the waves no energy in total. Between lengths kx it does (check 2: +0.50, -0.49, -0.01 of the traffic in a random state, sum 3e-16) | no: N = 0 also passes |
| Momentum | N has no mean along x, so it never pushes the mean or a streak directly. It acts only through the wave stress it alters | no |
| Helicity, uniform carrying, turning frame | all respected by N, and by N = 0 | no |
| **Budgets** | **Without N each kx has its own closed budget:** its growth rate on the streaks must average to zero by itself (check 2b: no kx forces another) | **shows what is lost** |

**Why the restricted model has few waves (derived).** Growth on given streaks is a smooth function of kx. A smooth function is zero only at separate points. So only separate kx survive.
In a layer with no size of its own, the motions at height y need lengths in proportion to y, a whole range. My reading, not proved: this is why its slope is wrong.
**With N, long-run:** growth(kx) = -(energy received by kx)/(its energy). Since the sum received is zero, **some lengths must be growing donors and others decaying receivers.**

**Left over after all exact statements:** for each triad, how long the three waves stay together. The size of the first kick is exact (B itself). Conservation laws cannot give the time.
So the time must come from motion that is carried, not from another conservation law.

# Who is kept, without the word "along"
Kept = every motion w that the mean gradient does not tilt: **(grad U)^T . grad w = 0 everywhere** (transpose acts on the direction in which w varies). Tensor, no number, blind to uniform speeds.
- Plane channel, Couette, moving or unequal walls with one flow direction: U'(y) dw/dx = 0, so exactly the streaks. Pipe, curved channel: use the gradient of angular speed; gives motions unchanged along the pipe or around the axis.
- Box without mean shear: everything is kept, so the equation **is Navier-Stokes there**. Turning box: the same in the frame that turns with it.
- Shear whose direction twists with height, or a jet that spreads: nothing but the mean is strictly kept. No streaks survive the definition. **It jumps**; see weak points.

# Form 1. Strangers (carried draws; the best form)
M copies of the waves share one kept motion. Signs s_mab = +1 or -1, drawn once by coin toss, unchanged when m, a, b are swapped.

    dK/dt   = P_K[ B(K,K) + (1/M) sum_m B(u_m,u_m) ] + nu Lap K + driving (+ Coriolis)
    du_m/dt = A[K] u_m + (1/M) sum_a sum_b s_mab P_W B(u_a,u_b)          m = 1..M,  M -> infinity

One copy with sign +1 is Navier-Stokes exactly (check 1b, 4e-16). Deleting the last sum gives the restricted model. The only new thing is who meets whom.
**In averages, M -> infinity, K given** (a,b independent draws; G = response of a wave):

    (d/dt - A) G(t,r) = int Sig(t,q) G(q,r) dq ,   Sig(t,q) w = 4 < B( a(t), G(t,q) B(a(q), w) ) >         loss of identity
    (d/dt - A) C(t,r) = int Sig(t,q) C(q,r) dq + int D(t,q) G(r,q)^T dq ,  D = 2 < B(a,b)(t) B(a,b)(q) >     loss + kicks

This is Kraichnan's direct-interaction theory for the waves only, streaks exact. **Times and sizes come out as Sig, G and C: none is chosen.**
- **Exact:** the K and A[K] terms; the kick size (check 3: ratio 1.007 over 60 draws, 1 expected; follows by counting pairs for any M); energy and helicity together over all copies
  (check 1: 4e-16, 1e-15; with signs that are not swap-proof 0.26 and 2.6, so the check can fail).
- **Averages possible:** always, because they are averages of real fields. No negative energy can occur.
- **Uniform carrying:** exact, since a uniform speed belongs to K. **Carrying by long tilted waves is not:** strangers feel it as scrambling (weak point 1).
- **Turning:** linear, in A and K, exact. **No-slip, pressure at walls:** hold in every copy. **Near-wall stress** goes to zero as y^3 or faster, copy by copy.
- **Pure viscosity:** waves zero stays a solution, stress zero, laminar flow exact. **No viscosity:** energy kept; no length enters, so y -> c y is a symmetry.
- **Assumption:** strangers replace acquaintances for wave-wave-wave triads.
- **Choices (4, none a fitted number):** (a) the kept set is the untilted one; (b) strangers; (c) all copies share one K, that is, streaks are taken as endlessly long;
  (d) signs fixed in time. M is a resolution, not a choice: M and 1.5 M must agree.
- **Numbers in it:** 1, 2, 4 from the square of a sum; 1/M from averaging. Nothing else.
- **Kill for the form:** M converged and the mean flow worse than with N deleted; or the slope drifts with speed.

# Form 2. Stand-in carriers (an operator that only rotates the wave field; one draw at a time)
Exact fact: N = -P(u.grad)u, and for **any** divergence-free carrier a that respects the wall, b -> -P(a.grad)b keeps the energy of b (check 4: 2e-17). So put another copy in as carrier, briefly:

    du_m = A[K] u_m dt - P_W P( da_m . grad ) u_m   (midpoint rule),   da_m = sum_{j not m} ( 2 T_j/(M-1) )^(1/2) u_j dW_mj
    1/T_j = [ int |u_j.grad K|^2 / int |u_j|^2 ]^(1/2)       K as in Form 1;  dW = independent random steps

**Here the kept motion supplies the time:** how fast its gradients stretch the carrier. The carrier supplies the size.
- Exact: energy of every copy by itself; possible averages; no-slip; uniform carrying. A long carrier shifts a wave bodily and costs it nothing, so long waves do no false damage. Turning exact in A.
- Not exact: the kick size (the carried wave does not answer back by stretching); helicity (check 4: 0.02, not 0).
- **The energy law does not pick the operator.** Turning, -P(curl a x b), also keeps energy and equals carrying when a = b, yet for a stranger the two differ by 1.85 times (check 4b).
- Choices (5): carrying rather than turning; the rule for T (factor 1); no memory between steps; kept set; shared K. T moved by 1.5 moves the scrambling by the same 1.5: I expect a visible change.
- Where nothing varies in K there is no time: motion with no gradient in K has no scrambling and falls back to the restricted model.
- Kill: answer moves by more than the test's band when carrying is swapped for turning.

# Form 3. Meet once (an integral over history, averages of waves on given streaks)

    dC/dt = A C + C A^T + (b T + transpose) ,    T(t) = int_0^inf dq  G_k G_p G_q (t,t-q) [ kick source from C(t-q) ] ,   dG/dt = A[K(t)] G

The first-order effect of N, with viscosity and the streaks' own tilting as the only clock. K moves exactly, driven by the stress in C.
- Exact: first order in N; energy triad by triad; uniform carrying; turning; walls. Choices (3): stop at first order, kept set, shared K. No number.
- **Not guaranteed:** possible averages. **Trouble I derived myself:** donors grow on the streaks (see above). Three donors that form a triad grow together, and the integral then has no finite value.
- Without shear only viscosity ends the memory (in a sheared far field likewise for motions that hardly tilt).
- **PARKED.** Missing: a derived loss of identity in G. Adding the one from the same expansion gives Form 1's averages. So Form 1 is the repair, not a rival.

# Form 4. Drop only what the mean breaks first (a rule for triads; one field, no copies)
    du/dt = B(u,u) - P_Q B(Pu_Q, Pu_Q) + nu Lap u + driving ,      Pu_Q = P_Q u = the waves tilted faster than they live
    tilt rate = |(grad U)^T . grad w| / |grad w| ,      life rate = energy passing through w per time / energy of w ;    Q: tilt rate > life rate
- Exact: energy and helicity for **any** set Q (check 5: 1e-17, 0). One real field, so averages are always possible. Uniform carrying, turning, no-slip, viscosity as in Navier-Stokes.
- **Joins smoothly to no shear:** weak shear tilts only the largest swirls, so Q shrinks to nothing and the equation becomes Navier-Stokes. The border size sqrt(loss/S^3) appears by itself.
- It says the restricted model erred by also dropping exchanges among waves that are hardly tilted.
- Choices (3): compare at factor 1; the way life is measured; one verdict per wave and not per height. Moving the factor by 1.5 moves the border, inside the energy-carrying sizes.
- **Danger, with a rough size:** in a log layer, streaks of strength about 2 u_tau and spacing about 4 y (from memory, for size only) tilt a wave at about 3 u_tau/y; the mean tilts it at about 2.5 u_tau/y times kx/|k|.
  So most waves may count as kept, and the form is then **Navier-Stokes under another name**. How much Q holds must be reported before anything else.
- Kill: Q holds almost no exchange (hollow), or the answer moves with the factor.

# Every flow
| Flow | Forms 1 to 3 | Form 4 |
|---|---|---|
| Still or turning box | Navier-Stokes itself, so its box constant is that of the full equations and earns no credit | same |
| Uniform shear, any strength | streaks kept, the rest strangers; box size must be converged, as in any simulation | small swirls exact, large tilted ones restricted |
| Channel, pipe, Couette, moving or unequal walls | as written; only the wall condition changes | as written |
| Curvature | kept = unchanged around the axis (Goertler rolls) | as written |
| Jet, wake, layer that grows in time | kept = unchanged along the stream | as written |
| Jet that spreads in space, step, twisted 3-D layer | only the mean is kept; all other motion strangers | as written, no special direction needed |

**The 1-D mean** follows without a further step: average K over x, z and time. Then nu U' - <K_x K_y> - <<u v>> = total stress, which the driving and geometry fix. Pipe and Couette differ only in that right-hand side.
In 2-D and 3-D the fields are already 3-D; only the averaging changes.

# Cost of one low-speed wall solve (Re_tau about 180), counted, not timed
Counted grid with dealiasing: 96 x 65 x 96 = 6.0e5 points, 20 000 steps, 3 stages, 1.5e-6 s per point and stage (my assumption for spectral code): **15 core hours for one full field, which is Navier-Stokes itself.**
| Form | Count | Core hours |
|---|---|---|
| 1 | transforms grow as M, products as M^3 but cheap pointwise; M = 8 / 16 | **about 130 / 310; both are needed, so 440** |
| 2 | M = 16, steps about 40 times shorter because random kicks move waves far | about 10 000 |
| 3 | about 200 draws, two fields each, if low rank suffices | about 6 000 |
| 4 | one field; the set Q found again two or three times | about 15 to 45 |

**None is cheaper than the full equations at this speed.** Once all kx are alive again, the restricted model's saving is lost. Forms 1 to 3 pay to learn what matters; the averaged Form 1 would be the cheap version, if ever reduced.

# Predictions, in words only
- **The surprise (Form 1 and the core):** in a channel, shuffle the partners in every wave-wave-wave exchange among strangers. All lasting wave packets lose their shape, yet the mean velocity stays much closer to the
  true one than when the same exchange is deleted. People who credit hairpins and packets with the log layer should expect the opposite.
- With exchange, a continuous range of kx lives at each height; on given streaks some grow and pay, others decay and are paid.
- Form 1 slope: well below the restricted model's. At very high speed I expect a slow drift from weak point 1.
- Uniform shear: Form 1 loses its energy too slowly to small sizes at high Reynolds number; Form 4 does not. Form 2 depends on its operator.
- **What would hurt the core:** strangers and deletion give equally wrong mean flows with M converged and long-wave carrying removed as a cause.

# Weak points, as facts
1. **Form 1 lets long tilted waves scramble short ones merely by carrying them.** Known for this theory: small sizes follow k^(-3/2), not k^(-5/3), so with shear and very high Reynolds number there is no true Kolmogorov constant.
   In the log layer the false rate can grow like the square root of ln(h/y) (DERIV_CHANNEL_CLOSURE 5.2, there for all large motions; here only the waves' share, as streaks are shared).
2. **Form 1 jumps at zero shear:** exact without shear, strangers with any shear at all. A weak-shear test sees the strangers, not the limit. The same jump sits in twisted and spreading flows. Form 4 has no jump, but may be hollow.
3. Streaks shared by all copies are endlessly long. In a real, endless channel the average along an endless line has no streaks at all: true streaks are long, not endless.
4. Four choices remain in the best form. None is a number, but each is an assumption that can be wrong.
5. Not checked: grid-independence, whether Form 1 stays turbulent, uniqueness of Q, reality of the high-speed drift, a rule for the kept set inside a turning frame that also has shear.

# Forms tried: 10 (4 above, 6 dropped or parked)
| Tried | Why set aside |
|---|---|
| Smallest N that obeys all exact laws | the answer is N = 0: conservation cannot supply the missing part |
| Two copies that carry each other | becomes, exactly, the equations of a conducting fluid with a magnetic field (Elsasser form): another physics |
| Ring of copies, each carried by the next | long waves carry carrier and carried apart: same false scrambling as weak point 1, without the exact kick |
| Kept set by an average along the mean path over a memory time | not a clean split, energy is lost at the seam; the time would be chosen |
| Tilt by the mean against tilt by the gradient of all swirls | that gradient is ruled by the smallest swirls and grows with speed; keeps everything |
| Family tree of copies: long motions shared by all, short ones branching | would cure weak point 1; PARKED, needs a branching ratio (a choice) or a derivation that the ratio does not matter |

**Avoids the ledger:** no local viscosity law, no carried length, no wall-owned length, no lag constant. **Relatives:** the restricted model, its generalised version with a chosen cut (from memory), Kraichnan's random-coupling model (from memory). Novelty not searched.

# QUESTIONS FOR THE LIBRARIAN
1. Has anyone run a wall flow with random-coupled wave-wave exchange and exact streaks, or swapped wave-wave phases in a channel simulation?
2. Does the generalised restricted model approach the full slope as its cut is raised, and how fast? That bears on Form 4.
3. Our eighth form and Form 1's averages share the source. Has the direct-interaction loss ever been tested in our given-stirrer problem?
