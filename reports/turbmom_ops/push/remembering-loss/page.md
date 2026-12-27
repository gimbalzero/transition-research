# A loss that remembers, read on paths: when is there a system behind it? (Mechthild, 27 December 2026)
**JUDGED (Kunegund, `judge/push_remembering_loss_derivation.md`, 27 December 2026): SOUND WITH LIMITS.** The ceiling by label is exact for any start; as a cap for the exchange it is unsound. Form 1 is the known direct-interaction loss with Kaneda's path factor. Form 2 is incomplete as printed and its l is matched, not derived. These words replace the text below, which stays as written:
- Line 1: "Taken bare, with linear answers inside, the one remembering loss that is right at second order grows with strong partners (11 to 33 at S a = 5, strength 10, by set-up)."
- Line 4 and "It says of the cap": "The exact answer passes R(t) by -(X + F)a wherever exchange plus strangers' pushes take energy: in fed swirls, and in decay without any main flow."
- Section 1: "Its strain half passes only where it takes in every direction; in simple shear it fails for both signs of S."
- Section 1: "The system is a family of motions; an equation with finite coefficients needs more."
- Form 2: "V must also turn in time; the exact turning fixes how."
- Form 3: "The label ceiling doesn't keep averages by place possible, so it can't replace the cap in the exchange."

**HINT: one hand, unjudged. Candidates, no evidence. Made-up partners, no flow solved, no energy or stress of a sheared closure computed, no line fixed beforehand.** Read at a453913c. S = main flow's gradient, a = age.

**In five lines**
1. **Remembering alone doesn't cure shear.** On paths there is only *one* remembering loss that is right at second order for a nudge at every moment. Used as it stands it has no bounded system behind it once the main flow acts: with strong partners its answer *grows* (22 at age 5/S, strength 10), where the rate fades. Without main flow and viscosity it is bounded, by proof.
2. **(a) One system can have both,** bounded and right turning, through S t³ and at every strength of the partners, for a round start. I write it down (form 2). Its price: a second crowd that the main flow feeds up to 2.3 times faster than any real swirl. So "can't" is false at this order; what fails is taking the exact second-order loss as it stands.
3. **When does a system exist? Exactly when the answer is itself a possible two-time average** (section 1).
4. **(b)** Read on paths, C = G R(s) holds from a Gaussian start at label time s. But the ceiling isn't R(t): it is the energy *by label*, Q(t,s), which pays only what pressure takes. **In the exact fluid a swirl that the main flow feeds in a steady state breaks the ceiling R(t) from age zero.** The working candidate's cap forbids that.
5. *Weakest points:* form 1 has nothing safe in shear; form 2's second crowd is algebra, not physics, and its late age is a choice; form 3 rests on form 2 or on fresh copies for each birth, and Q isn't solved.

## 1. Two facts used below
**A. The one loss.** Write the next form's second-order rate as dG/dt = L G + M(t,s) G, s the nudge, E linear motion. If a loss that remembers is to equal it for *every* s, then, by differentiating in s,

    dG(t,s)/dt = L G - int_s^t Sigma(t,r) G(r,s) dr,        Sigma(t,s) = [d/ds M(t,s)] E(t,s)          no freedom at second order

Partners are labelled at r, where the loss begins, not at the nudge. So Sigma doesn't know when the swirl was nudged.
**B. The test for a system.** There is a linear system (any strangers, any draws) in which energy grows at most as exp(2 lam a), and whose average answer is G, *if and only if* exp(-lam |t-s|) G(t,s), completed by its mirror image, is a possible two-time average (all block matrices >= 0). Proof: such a kernel is V(t)^H V(s) with length-keeping V; turn V(t) into a full turning W(t)^H; then W(t) W(s)^H is the system. The other way is textbook (dilations of contractions, from memory). *Smooth G assumed.* For any one loss: exp(-lam a) Sigma a possible average, and L at most lam, suffices for |G| <= exp(lam a).
Main flow changes the piece that is away by 2(t-s)N, N the scattered part. Its **turning half is an antisymmetric matrix and passes test B; its strain half passes for one sign of S only.** That is why turning was easy and strain wasn't.

## 2. Three forms
### Form 1. A tree of strangers (algebraic loss, answer times average)
**Core.** What partners take from a swirl isn't lost at once: strangers hold it and can hand it back.

    Sigma_k(t,r) = 2 sum_q (k.C_q(t,r).k) e_q e_q^T g_m(t,r),   e_q = P_k q/|m|,  m = k+q,  C_q = G_q R_q,  g_m = the stranger's own answer = G_m
    exchange: 1c's T with these G (one trio number for all three legs, so energy per trio is exact)

**System** (no main flow): dw/dt = -sum_q v_q z_q, dz_q/dt = v_q.w - (its own strangers, and so on), v_q = sqrt2 (k.u_q) e_q. Each stranger has a family of its own, never shared. With many weak branches this is the equation above; energy of swirl plus tree is kept in every draw.
- *Bounded, by proof:* |G| <= 1. *Averages, by proof in steady round flow:* if all G are possible averages, so is Sigma (products of possible averages are possible), hence the new G. C = G R then holds for a real process, and an empty swirl can't be drained. `tree.log`: lowest cosine transform zero within the step's error (-4e-4).
- *Against Kaneda's equation* (loss as a rate, no g_m), same made-up spectrum: the area of G is 4 to 22% smaller for all but the largest swirls, and G dips to -.01, -.03, -.06. **So his constant moves; I haven't solved for it.** The book's measured memory is also shorter than his; I knew that, so it is no support.
- *With main flow:* put Sigma from A. S t³ and turning are then exact, and test B fails (table). *Viscosity:* the same; exact second order gives 1.3 to 1.5 > 1 at strength 100, nu k² = .3. Leaving nu m² on the strangers alone is bounded but misses part of the real viscous term.

| Given partners, S = 1 (`strength.py`, `more.log`, `fine.log`): largest answer | age 2: strength 1 / 10 / 100 | age 5 |
|---|---|---|
| loss as a rate | 1.10 / 1.02 / 1.0 | 1.1 / 1.0 / 1.0 |
| the same loss, remembering | 1.10 / 2.2 / 3.2 | 4.1 / **22** / 79 to 93 |
| any energy-keeping system could reach | 2.7 | 12.2 |

Least lam that passes test B: 1.7 to 1.8 S to age 2 (settled in steps, 1.4 with more directions); beyond age 3 it isn't settled. A real swirl allows .5 S. Lasting partners, linear answers inside both forms. At strength 10, age 5, the five waves tried reach 8.6 to 22; with partners that fade at rate S, 1.9 to 5.0.
### Form 2. Rides and strangers (a system first, equations second)
**Core.** Pressure only turns marked fluid. The main flow acts where the piece has been carried to.

    crowd 1:  dW/dt = -(grad U) W - D^T lam,  D W = 0,   D = grad at places moved by given partners, many copies: 1/sqrt(N) random phi on D's part linear in the shift
    crowd 2:  dW/dt gets  - V(t) z,    dz/dt = l z + V(t)^T W
              V V^T = H/2 (H: strength of the pair-average loss),   l = V^-1 [Q_exact - Q_ride] V^-T,   Q = strain asked of the piece away

- *In every draw:* d(|W|²+|z|²)/dt = -2 W.e.W + 2 z.l.z. Partners never feed; only the main flow does. l is built from today's pair averages, no number.
- *S t³:* turning all from crowd 1 (Irmela), strain completed by l. `both.log`: miss 1e-4 to 7e-4 (first order in the step) for nudges at the start and later; largest answer stays below 4.1 while strength goes from 1 to 1000 (bound 3.3 to 5.6; V and l held constant there).
- *What l asks* (`crowd2.log`, 24 gradients, partner sizes .3 to 6): up to **2.28** times the fastest squeezing of the main flow. In simple shear with k across the shear plane: .36 S for partners larger in wave than k, .80 S for long ones; a real swirl gets .5 S.
- *Carrying:* D and H hold gradients of partners only, so a uniform speed of any copy does nothing, at all orders. A partner linear in space is exact at second order only. *Viscosity:* nu D.D keeps crowd 1 bounded; its share in l isn't worked out.
- *Choices:* the split into two crowds (Irmela's); that a stranger moves by exp(int l); its own forgetting; phi. *Averages:* the system gives its own; R at later places isn't among them.
### Form 3. The ceiling falls by pressure, not by the whole bill (a carried quantity)
**Core.** Memory on paths is limited by the energy marked fluid still holds by *label*, not by the energy found at that size now.

    Q_k(t,s) = <W_k W_k^H>(t), labels and part across k taken at s      exact: C(t,s) R(s)^-1 C^H <= Q(t,s)
    age zero:  C' = L R,   Q' = L R + R L^H,   but  R' = L R + R L^H + X      exact, any flow: slow pressure is a gradient there and drops out
    carried:   Q = G R(s) G^H + int int G(t,r) F(r,r') G(t,r')^H,    F = <V z z^H V^T> >= 0,   same V as in the loss

- *Two bills, explained:* X (energy by size) = pressure + relabelling. Relabelling moves energy between sizes and forgets nothing. At second order, without main flow, what pressure takes from the velocity by label reappears as the part *along* the wave at label m, energy exact (by hand; `shares.log`, 3336 against 3327 by draws).
- *What it says of the cap:* G R G^H <= R(t) reads 1 + a(L + L^H) <= 1 at small age. In a steady state without stirring L R + R L^H = -X, so it is broken wherever the exchange *takes* energy, that is at every swirl fed by the main flow. There the cap acts from birth and spoils the exact start. In round stirred flow it is idle.
- *System:* fresh copies for each s (the judged path copies, or form 2). Then G R G^H <= Q by construction and no cap is needed for G. *Not shown:* that R, built from such G, stays possible.
- *End:* labels get rough with age, so the energy at one label wave should thin out. Hoped, no proof.

## 3. The two questions
**(a)** Not excluded: form 2 is the example, for round partners through S t³, for nudges at all moments. Assumed: a linear system, given partners, energy fed by the main flow at a bounded rate. What *is* excluded, with the same assumptions: the bare Sigma of section 1, for all strengths, with feeding at the real rate S/2 (it needs 1.15 to 1.86 S at S t³, k across the shear plane). A system whose crowd 2 stays within the real rate: open; within this family it can't.
**(b)** C = G R(s) needs label time s and a Gaussian start there; later trios add a term, small in the order kept but there with viscosity or main flow. In a steady flow no single set of settled fields can have C(a) = G(a) R with the exact slope where the main flow feeds: a settled average never exceeds R. So with main flow C at places must be carried on its own, or C = G R kept with labels and Q carried beside it.

## 4. Forms against demands
| | 1 tree | 2 rides + strangers | 3 label ceiling |
|---|---|---|---|
| Second order | all ages with Sigma of A: *by hand* | through S t³: *shown* (round) | as its system |
| Turning, strain at S t³ | exact, but then unbounded | both: *shown* | as its system |
| Bounded, no main flow | *by hand* (proof) | *by hand* (proof) | *by hand* |
| Bounded with main flow | **missing** | exp(up to 2.3 x squeezing x age): *by hand*, runs agree | by Q; Q's size *missing* |
| Memory ends | area finite without flow; else *missing* | *missing* | *hoped* |
| Viscosity | bounded or exact, not both | bounded *hoped*, exact *missing* | slope exact; rest as system |
| Slow carrying, constant / linear | all orders / second order: *by hand* | the same | exact |
| Energy per trio | *by hand* | T beside it, *by hand* | the same |
| Possible averages | steady round flow: *by hand*; else *missing* | its own only | *missing* |
| Walls | pressure without flow through the wall keeps a square; streaks don't forget streaks; no slip by viscosity alone: *by hand* | the same; l at walls *missing* | bound *by hand* |
| Cost | steady: one partner sum per age, about 1c's; with shear one per pair of ages, as the candidate | 3 to 10 times the candidate (guess) | form 2 per birth; steady: once |

**Surprises.** *1:* without viscosity a nudge's answer dips slightly below zero before it ends. *2:* a hundred times stronger partners don't change how far a sheared swirl can grow. *3:* in steady shear marked fluid at first remembers *more* than the swirl's present energy "allows": C R^-1 C^H - R = -X a.
**Tests I'd fear.** *1:* its constant in the box against Kaneda's. *2:* lopsided partners, and exact draws at S t = 1 to 2: l may be the wrong thing at once. *3:* C, Q and R of an exact sheared box at small age. If C R^-1 C^H stays below R(t) at swirls the shear feeds, my slope is wrong and the core falls.
**A trap, by hand:** if strangers are *shared* (true copies on paths, the part along m belongs to all trios), that part is lost at a rate about the root of sum q² R_q, set by the smallest swirls. At high speed forgetting would then switch itself off. The tree avoids it; the path copies of `system-behind` may not.

## 5. Archive, sources, not checked
**Ours, searched** (memory integral, delayed, whole memory, auxiliary, positive average, label): *seventh form* (memory whole in age, but a *rate* that grows with it; no main flow); `DERIV_LRA_T.md` 9.23 (auxiliary variables *fitted* to a kernel; here they follow from the averages); summed ladder (Mori; one swirl's own series, not a tree of partners); Irmela's 1b (form 1's loss without a tree, main flow not in the piece away). *R by place isn't energy by label* is Rosvita's remark; its use as the ceiling I didn't find.
**Sources.** Kraichnan 1961 through the prior-art report. [Eyink & Frisch](https://arxiv.org/abs/1011.2383): search summary, "so far no random coupling model has been found for the Lagrangian variants of DIA". Two more searches for a Lagrangian system or a positive loss: no hit in the summaries. Dilations, Bochner, Mori: from memory. Nothing is called new in print.
**Not checked.** Lopsided partners in form 2; crowd 1's many-copy equations (expected, as the judge said of the path copies); late ages of l; walls beyond algebra; every cost. The strain asked at S t³ uses Irmela's series program, tied to the judged numbers by her log only. Programs beside this: `window`, `crowd2`, `both`, `strength`, `more`, `fine`, `tree`, `shares` (.py, .log); `rides.py`, `kernel.py` are copies. Nothing refused, no closed file opened, repository untouched.
