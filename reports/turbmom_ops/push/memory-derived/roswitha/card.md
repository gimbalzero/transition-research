# The memory of three swirls under shear: where it closes (Roswitha, 2026-12-26; paper only, unjudged, `HINT`)
**Answer in five lines**
1. **One fault or two?** Can't be told. *If* both gaps were due to memory, no statement about how strong the shear is, and no common factor, could turn both. A statement that treats parts of a trio differently could in principle; mine doesn't.
2. **A law:** no. The memory is fixed without a number when one partner is very long: it is the way a sheared state returns to round. For partners of like size the same argument needs the memory of four swirls. There it closes.
3. **By-product, needs no measurement:** any closure in which three scalar memories multiply gives thin trios a direction-to-momentum ratio C2/C1 of exactly 4/5 in a k^(-5/3) range, whatever the memory curve. Its own settled answer to shear should be the same and isn't (1c: 0.035/0.408).
4. If one insists, one closed law follows with no number (Form S, section 4). It contradicts itself in C2 and lies in a family the archive has already found wanting. I hand it in as a worked object, not as something I believe.
5. Six forms tried, five discarded or incomplete, one closed.
## 1. One fault or two (conditional throughout; no cause and no number is taken from the box)
- **Strength can't matter in weak shear.** Exact, by symmetry: in a round state a rate that is the same for all directions can't change at first order in S, since no scalar is linear in a traceless gradient. C1 and C2 are first order.
  So "shear shortens (or lengthens) memory", as a statement about strength, leaves both untouched. Only the round memory itself, or a change that depends on direction or shape, reaches them. This holds for a settled round state, not for strong shear.
- **One factor on all fading** (archive): more fading raises C1, and it raises the late box momentum of 1c. If the gaps were due to memory, they would ask for opposite factors.
- **What is left:** two parts of the memory, one for handing energy down, one for returning to round. *If* the gaps were due to memory, the first would have to last longer than in 1c and the second shorter. That can be written as one sentence, but it is two unknowns.
- **My own statement (section 2) isn't that sentence.** It replaces 4/5 by a smaller C2/C1, so long partners hand less energy down for the same work. In the box, if it acted there at all, that would raise the energy and not lower it. The box has hardly any thin trios, so I expect little.
- *Not proved:* that no single statement exists. *Not separable with what we have:* memory against dying draws, few waves, stirring, chance.
## 2. The exact start, and the one place where memory is known
Notation of `exact_motion/equation.md`: R_k = <u_k u_k^H>, T_kpq = <u_k u_p u_q>, L exact linear motion (moving wave vectors included), b the exact triad term, X = b T + h.c., sigma(R) the Gaussian source.

    (1) dR/dt = L R + R L^H + X(T)                                            exact
    (2) dT/dt = (L_k + L_p + L_q) T + sigma(R) + F,    F = b on the irreducible four-swirl average        exact
    "Memory" is whatever F does. Write F = -Lambda T.                          definition; Lambda may depend on everything

**Thin trios.** Let q be much shorter than k (a long swirl), and let it be stronger: R_q >> R_k.

    (3) seen from the pair k, -k the long swirl is a uniform velocity (drops out) plus a uniform gradient a_ij = i u_i q_j
    (4) R_k given the history of a:   R_k[a] = R_k + ∫ ds chi_k(t,s) : a(s) + O(a²),   chi = first-order response to a uniform gradient
    (5) T_k,-k-q,q -> ∫ ds chi_k(t,s) : <a(s) a*(t)>          (a followed along the flow; the uniform carrying has dropped out)

| Step | Status |
|---|---|
| (3) | exact as q/k -> 0. Checked: error 0.20, 0.020, 0.0019 at q/k = 0.1, 0.01, 0.001 |
| (4) small swirls answer to a as they would to a main flow | needs scale separation and a weak a on their clock. The long swirl's link to the energy supply drops out by symmetry: <u_i(x) eps(x+r)> is a solenoidal round vector, regular at r = 0, so it is zero |
| (5) push of the small swirls back on the long one | dropped, small as R_k/R_q. Holds for a falling spectrum, fails at the largest sizes |

So *the memory of a trio with one long partner is chi*: how sheared turbulence builds up and returns. Weak shear isn't an extra test of a closure. **It is the thin-trio corner of round turbulence**, and it holds at all times, not only early.
This is the archive's counting demand (Astrid, Ebba) read as a statement about T instead of about R. The principle isn't mine; the use for the memory, (6) and (7) are.

## 3. What it says about every closure whose memories multiply
In a round state the memory of one leg is a number times P_k (Kaneda, forms 7, 8 and 1c, classical closure). Then for a thin trio, with nothing else assumed:

    (6) T_thin = [ ∫ G_k(tau)² G_q(tau) dtau ] x (L_a R_k + R_k L_a^H)

The bracket is one number per size. So T_thin has the shape of the *early* answer for ever. For R ~ k^s, sums over a shell give C1 : C2 = (7+s) : (-1-s), hence

    (7) C2/C1 = 4/5 at s = -11/3 (1/2 at s = -3),  for every memory curve and every constant in it

But chi of the same closure contains more: the neighbours' feeding and the shear's action on T. Its settled value is C2/C1 = 0.035/0.408 for the eighth form (archive, screen-grade; the cap is argued to be second order).
**So a product of scalar memories fails the counting demand in the thin corner, unless its own settled ratio happens to be 4/5.** (6) and (7) are exact for the closure; that 1c fails rests on one screen-grade pair of numbers.
*Why it matters.* For a lopsided state, exactly: energy gain of a shell = work + d/dk (inflow), work ~ C1, inflow across k ~ -C2 (checked). C1 is what long swirls pay in, C2 is what they push across size k. A product memory ties the two together; the dynamics doesn't.
*What it isn't:* a proof that memory is behind either gap. It is an inconsistency of the form with itself.

## 4. Forcing it to close: Form S, complete
**Assumption 1 (the main one):** each swirl forgets at one rate m(k), the same in all its trios and for all parts of T: Lambda = m(k) + m(p) + m(q).
**Assumption 2:** the forgetting acts on the T of now. **Assumption 3:** a weak probe doesn't change m (exact in a round state, by section 1; assumed elsewhere).
**Choice 1:** m depends on size only, not direction. **Choice 2:** of the two conditions in (5), work is kept and direction given up. **Choice 3:** probes are the five strains, weighted equally.
No number. m is fixed by (5): *a long swirl does the same work on small ones whether counted as main flow or as turbulence.*

    (8)  dR/dt  = L R + R L^H + X(T)
    (9)  dT/dt  = (L_k+L_p+L_q) T + sigma(R) - [m(k)+m(p)+m(q)] T
    (10) dR1/dt = L R1 + R1 L^H + L_a R + R L_a^H + X(T1)                                   for each probe strain a
    (11) dT1/dt = (L_k+L_p+L_q) T1 + (L_a on k, p, q) T + sigma'(R)[R1] - [m(k)+m(p)+m(q)] T1
    (12) m(k)   = - sum_a a : <X(T1)>_k / ( 2 sum_a a : <R1>_k )                             <>_k = sum over the shell of size k

Start: R1 = T1 = 0. Then R1 ~ t and X(T1) ~ t², so m starts at zero and grows as t. L_a is the linear operator of the gradient a alone, wave-vector motion included; viscosity sits in L; sigma' is the derivative of sigma. In a round state one probe is enough.
*Why (12):* by (9) the thin trio obeys dR1/dt = L_a R + h.c. - 2 m R1, and by (10) the closure obeys it with X(T1). The work parts agree at every time only if (12) holds.

**First order in the shear.** Early: (10) without exchange, the exact answer, C1 = (2/9) Ko t/t_N, C2 = (8/45) Ko t/t_N. In between: (10), (11) with a = the shear. Settled, k^(-5/3), m = lambda eps^(1/3) k^(2/3):

    (13) thin route:  C1 = Ko/(9 lambda),   C2 = (4/5) C1
    (14) own route:   (C1,C2) = M^-1 [ lambda (2/9, 8/45) + (Ko/lambda) g ]        M, g: pure numbers from the triad sums
    (15) no net storage of energy:  Ko = kappa lambda^(1/2)                        kappa: a pure number from the triad sums
    (16) C1 equal in both:  lambda^(3/2) = kappa (1/9 - g1)/r1,   r1 = [M^-1 (2/9, 8/45)]_1,  g1 = [M^-1 g]_1

One positive solution if (1/9 - g1)/r1 > 0, none otherwise; I haven't evaluated it. **C1 Ko = kappa²/9 for any lambda:** in this family momentum and box constant are tied.

| Demand | Form S |
|---|---|
| A no number | Met: three assumptions, three choices, no number |
| B no swirl-on-swirl | Met: b = 0 gives X = 0, m = 0, (8) is exact linear motion at any shear and turning |
| C uniform velocity | Met: only same-time averages occur, and L leaves out the carrying, whose phases cancel in a trio |
| C long slow partner | **Half met:** work agrees by (12) in a round state; direction doesn't, (13) against (14). With strong main shear not even the work is exact, since L mixes the two parts |
| D energy | Met: one T per trio and b_k + b_p + b_q = 0 |
| D possible averages | Round state: met if m >= 0 (the known random-coupling model for this family). Under shear: **not guaranteed, they may go negative**. m >= 0 isn't proved either |
| E round state | Ko from (15), (16); skewness from the solved state. To be computed |
| F weak shear | Early: exact. Later: (10), (11), a prediction |
| G rotation, strain | Defined through L, no flow label. Between walls: (3) needs size separation from the wall and shells don't exist; not defined. T needs three heights, one time instead of all ages: still far too dear |

**Limits.** *No shear:* the classical closure with its number derived instead of set. *Fast shear:* linear motion in R and T, exact as S grows at fixed time; later (12) can fail, because its denominator can cross zero.
*One long slow partner:* above. *No exchange:* exact.
**Weakest step:** assumption 1. By (7) it is inconsistent as soon as the own route gives C2/C1 other than 4/5.
**The archive speaks against S.** `pieces.md`: the classical closure with memory unchanged by shear can't meet Ko, skewness and C2 together for any value of its number from 0.20 to 0.80.
S gives m a different cut but in the k^(-5/3) range it is that family. That work was *stopped* there, rightly.

## 5. The step where it closes
Drop assumption 1 and ask for (5) in full. The loss must then be an operator on pairs. The form that keeps carrying out is

    (17) Lambda_kpq = K_kp + K_pq + K_qk - eta_k - eta_p - eta_q,     K_kp = return of the pair (k,p), eta = one swirl's own loss
         carrying a: ((k+p).a)² + ((p+q).a)² + ((q+k).a)² - (k.a)² - (p.a)² - (q.a)² = ((k+p+q).a)² = 0
- **Known without a number:** K_kp when k + p -> 0. It is minus dX/dR, the linearised exchange of the closure itself.
- **Missing:** K_kp when k + p = -q is as large as k. Its triads (k-s, s, p) don't close, so each carries a phase from uniform motion; only the fourth swirl q takes it away. So K_q needs the memory of four, and four need five.
- **Status:** the ladder is the archive's (Anselm, Astrid). New is that its lowest corner needs no cut. That the rest can't be had some other way is **not proved; I didn't find it.** An interpolation from q = 0 to q ~ k would close it. That is a chosen function, so I stop.
## 6. The other forms
**Z, two rates by shape (incomplete).** Same claim, both conditions kept: one rate for the energy's direction, one for its polarisation. Then C1 and C2 agree both ways.
Three gaps: which partner counts as "the long one" in a like-sized trio is a free function; the giver's own loss is free; the rate for direction blows up where C2 crosses zero, as it does in the classical closure (archive).
**E, least information (another physical claim, discarded by hand).** *Four swirls know each other only through pairs and trios.* Then F = b on the sum over m of T R_m^-1 T: no ages, shear exact, carrying drops out by itself.
But from a Gaussian start the exact four-swirl average at order t² holds the "push on a push" with half that weight and not all the terms. And without viscosity the equation is reversible in time, so near equal energy nothing is forgotten. By hand only.
**Also tried:** the pair-sum (17); four swirls as a sum over pairs (needs the same K); memory loss = a swirl's own energy drain (possible averages for free, but uniform carrying enters the loss and its split from the gain isn't unique).
**Count: 6.** S closed; Z and (17) incomplete; E, four-from-pairs and own-drain discarded.

## 7. Expectation, and what would kill
In words, not blind (I know the archive's numbers for the classical closure). S fails at least one mark: 19 in 20.
Settled momentum on the low side: 3 in 4; I went through (13) and (15) in my head with the published constant of that closure and wrote no value down. The two routes for C2 disagree clearly: 9 in 10.
- **Kills S:** no positive lambda in (16); m < 0 in a round state; or the two routes for C2 apart by more than the marks allow.
- **Kills the claim** ("a trio with a long partner forgets as sheared turbulence returns to round"): in one long simulation of round turbulence, thin trios whose C2/C1 stays near 4/5 while weak shear settles elsewhere, with size separation shown.
- **Kills section 3:** a second program finding C2/C1 near 4/5 for the settled eighth form.
**Cheapest next step:** that second program. It asks only whether 0.408/0.035 stands, minutes, no new form. If it stands, "memories multiply" contradicts itself in the thin corner of round turbulence, shown with no box and no measurement.

## 8. Earlier work
**Ours** (searched: squeezed, soft limit, consistency relation, thin triad, probe, counting, main flow, return to round, test-field, classical closure): the counting demand and its test;
build-from-counting and its ruling (way 4 needs the full first-order answer: my chi); trio form; the ladder; Tilda's report. `pieces/memory/large_as_main_flow.md` **not opened** (other branch): (5) may stand there.
**Published.** Nearest to (5): [consistency relations in cosmology](https://arxiv.org/abs/1302.0223) (search summary only).
Weak-shear law: [Ishihara, Yoshida & Kaneda 2002](https://tsukuba.repo.nii.ac.jp/record/17385/files/PRL_88-15.pdf) and [Yoshida, Ishihara & Kaneda 2003](https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf), known through our archive.
Nearest to S: eddy-damped closures with shear ([Mons, Cambon & Sagaut 2016](https://hal.sorbonne-universite.fr/hal-01429643v1/document),
our archive's reading) and closures that derive the rate ([Bos & Bertoglio 2013](https://arxiv.org/abs/1301.5519), machine summary of the full text; it uses particle displacements, round flow only).
Yoshizawa's two-scale expansion: search summary only; it expands in the mean gradient, with product memories.
Nearest to (17): Bethe-Salpeter, [Krommes 2002](https://bp-pub.pppl.gov/pub_report/2001/PPPL-3546.pdf) through Tilda; [Calzetta 2025](https://arxiv.org/abs/2509.03523), machine summary, no shear. I read no paper in full.
I found neither (7) nor a rate set by (12); five or six short searches, so **no novelty claim**.

## Lab book entry
### 12-26, how long do three swirls remember each other under shear? (Roswitha)
**Question.** Can the memory of a trio in shear be derived with no number? And could one statement about memory explain both of 1c's gaps, if memory were the cause?
**Reasoning.** Exactly, dT/dt = (L+L+L) T + sigma(R) - Lambda T, and Lambda is the unknown. One corner is known. If the partner q is very long, the pair k feels a uniform gradient a, so

    T_thin = ∫ ds chi_k(t,s) : <a(s) a*(t)>,     chi = first-order answer of R_k to uniform shear

The memory of a thin trio *is* the return of sheared turbulence to round. Now put in any closure whose memories multiply. In a round state they are numbers G(tau), so

    T_thin = [ ∫ G_k² G_q dtau ] (L_a R + h.c.)     ->     C2/C1 = (-1-s)/(7+s) = 4/5 at s = -11/3, for every G

The same closure's own answer to weak shear includes its neighbours' feeding and gives another ratio (eighth form, settled: 0.035/0.408). It treats a long swirl and a main flow differently.
Forcing one rate per size, Lambda = m(k)+m(p)+m(q), and asking that the work agrees gives m = -a:X1/(2 a:R1): a closed law without a number, but C2 still disagrees.
Asking for both needs the return K_kp of a pair with k+p = -q of like size. Uniform motion leaves a phase in it that only the fourth swirl removes. Four need five.
For the two gaps: a rate that is the same in all directions can't change at first order in S. So "strong shear changes the memory" never reaches weak shear, and a common factor moves both the same way.

**Outcome.** `HINT`, unjudged. No law. It closes at like-sized partners, at the memory of four. Not proved that nothing else works. One fault or two: can't be told; no single statement of mine turns both. Forms tried: 6.
**Broke on.** One rate per swirl. The momentum part and the direction part of a trio aren't forgotten alike.
**Taught.**
- Weak shear is not a separate test: it is the thin-trio corner of round turbulence. Ask a closure for it twice, once as main flow, once as a long swirl, and compare. No measurement is needed.
- C1 is the work long swirls do, C2 what they push across a size. A product of scalar memories ties them at 4/5.
- A closed law with no number isn't yet a derived one: look for the condition you had to give up.
**Unsure.** Whether 0.408/0.035 survives a second program; everything about 1c in section 3 hangs on it. Whether the long partner's own correlation decays slowly enough in real flow. Whether K at like sizes has some symmetry I missed.
