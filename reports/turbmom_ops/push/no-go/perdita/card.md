INVENTOR REPORT  blocker=can pair averages give the wall mean flow  commit=0fe2ce5  (Perdita, 2026-12-26; paper and made-up nets, unjudged)

# Can an equation on pair averages give the mean flow near a wall?

## 1. The answer in five lines
1. **For "any function of R and U" no such proof can exist.** I write down a rule that keeps energy and possible averages and whose only steady turbulent answer is the true one, on every flow of any list (Theorem 2). It is useless, because it has the answer inside.
2. The reason: in a steady flow R and U already fix N exactly. Two steady flows can't share R and U and differ in N. Twins exist only among **starts** (Theorem 1) or under **hidden stirring** (Theorem 3).
3. **For rules that see couplings only as squares there is a proof, on nets and not on the fluid:** two steady sheared nets with the same squares, one laminar and one turbulent. The error in the slope has no upper limit (Theorem 4).
4. That proof needs one premise: *the same rule must also hold for couplings that break the renaming rule.* Drop it and the proof stops, because squares plus the renaming rule give the sign back (Proposition 5, simplest case).
5. So pair equations are not excluded between walls. What can be excluded is a *way of deriving* them.

## 2. The classes, and what holds for each
Setting: plane walls at y = 0 and H, averages over the plan, L[U] holds shear, viscosity, rotation about the span, pressure, no slip.

    0 = G + nu U'' - d<uv>/dy          dR/dt = L[U] R + R L[U]^H + N          (E)

| Class | What the rule may read | All starts | Steady flows, unforced between walls |
|---|---|---|---|
| A. any function | R, U now; nu, Omega, the walls | **proof that it fails** (T1) | **exact rule exists** (T2): no proof possible |
| A+. geometry and forcing too | A, plus G and pair averages of random stirring | fails (T1) | exists (T2). With *stirred* flows, **fails** (T3) |
| B. two-time, any function | R(t,t') of the past, U | exact rule exists (section 4, L2) | exists |
| C. squares only | R (one or two times), U, L, and products of a trio's coupling with *itself*; one formula for every net | fails | **fails on a set of nets** (T4). On the true fluid alone: no proof |
| C+. squares and the renaming rule | C, plus the identity X+Y+Z = 0 | - | the proof of T4 stops (P5) |

"Fails" means: wrong on at least one member of the stated set. It never says which.

## 3. Premises, each to be attacked alone
| # | Premise | Mark |
|---|---|---|
| 1 | The swirl equation is linear part plus a quadratic part that does no net work | exact |
| 2 | Any divergence-free, no-slip field is an allowed start, so u' and -u' both are | exact |
| 3 | The rule gives one answer for one input | restriction |
| 4 | Each flow on the list has steady averages with finite energy and loss, and one of them is named "the true one" | assumed |
| 5 | Flows on the list are identified by walls, wall speeds, nu, Omega and G | restriction (unforced plane flow) |
| 6 | The rule isn't told the triple averages of the stirring | restriction (T3 only) |
| 7 | Couplings enter as products of one trio's coupling with itself | restriction (T4 only) |
| 8 | **One formula serves every sign choice, also those that break the renaming rule** | restriction (T4 only); the one the proof can't do without |
| 9 | Stirrers keep their value for ever (frozen), sizes equal, phases random | assumed (T4's extreme case only) |

## 4. Statements and proofs

### Theorem 1 (states; also unforced flow between walls from any start). Exact.
*No function N[R,U] is right for all starts. For every start with N not zero, on that start or on its reverse the rule misses dR/dt by at least the size of N.*
Proof. Compare the swirls u' with -u', in the same U. All pair averages agree. N is an average of three swirls, so N(-u') = -N(u'). One value F stands for both: |F - N| + |F + N| >= 2|N|, so the larger miss is at least |N|. QED
**Floor, for a turbulent steady state R*, U* and its reverse:** the stress rate is missed by at least

    | [ L[U*] R* + R* L[U*]^H ]_uv (y) |           (no data on triples needed)

It isn't zero as a tensor when U* is linearly stable, since then N = 0 would mean R* = 0.
*Limit.* The reversed state is an allowed start, but no steady wall flow need ever visit it.

### Lemma L1 (steady flows): why there are no twins there. Exact.
*Two steady unforced flows with the same nu, Omega, R and U have the same N, the same G, and the same two-time triple average.*
Proof. (E) with dR/dt = 0 reads N = -(L R + R L^H). The mean equation gives G. For two times, <n(t) u^H(t')> = (d/dt - L) R(t,t'). QED
So "same pair averages, different exchange" can't be used on steady wall flow, at any order of effort.

### Lemma L2 (class B): the past fixes the future. Exact for a finite net with bounded energy.
A net with quadratic, energy-keeping couplings has solutions analytic in time, with a radius that depends only on the energy bound. So R(t), averaged over a bounded set of starts, is analytic, and any short stretch of the past fixes all of R later on. A rule that reads the past can therefore be exact.
It is of no use, since it needs endlessly many derivatives. For the full fluid this needs smoothness that isn't proved in general.

### Theorem 2 (steady flows, class A): an exact rule exists. Exact under premises 4 and 5.
Let R_d be the true steady average of flow d, and R^ = R_d / tr R_d its shape. Read d from the state: walls, wall speeds, nu, Omega, and G as -(nu/H)[U'(H) - U'(0)], which is G in every steady state. Put E = tr R, P = 2 Re tr(L[U] R) (feeding minus loss), and any rate w > 0:

    N[R,U] = - (L R + R L^H) - (w + |P|/E) (R - E R^) + P R^                                   (*)

*Then:* (a) N creates no energy, for every R and U. (b) Averages stay possible. (c) Laminar flow stays a solution. (d) The only steady state with motion is (R_d, U_d).
Proof.
(a) tr N = -P - 0 + P = 0.
(b) dR/dt = -(w + |P|/E) R + (wE + |P| + P) R^. The second factor is never negative.
(c) R = 0 gives N = 0.
(d) Steady: the trace gives P = 0, then R = E R^. With rho(y) the <uv> of R^ and rho_m its depth average, the mean equation gives U' = U'_lam + E (rho - rho_m)/nu, so

    P/E = 2 [ - ∫ rho U'_lam dy - e^ - (E/nu) ∫ (rho - rho_m)² dy ],      e^ = loss of the shape R^         (**)

This is a straight line in E. It falls, because rho is zero at the walls and not zero everywhere. So it has one root. The true state is steady, so the root is E_d, and U = U_d. QED
Also kept: uniform speed along the walls, mirror images, turning, scaling, no slip, since R_d has them. *Not kept away from the steady state:* the exact answer to sudden shear, and laminar stability to weak motion. Both can be mended by fading (*) out far from R_d, but then (d) holds only near the truth.
**Meaning.** Nothing in (*) is fitted: R^ comes out of the equations of motion. So "nothing fitted, pair averages only, all exact demands" does not exclude an exact rule. What we really ask for is a rule *that can be evaluated without already having solved the swirls*. That is a statement about how R^ is obtained. I know of no proof technique that turns it into a "no".
*Check* (`exact_rule.log`, made-up matrices): energy 5e-15, possible to rounding, straight line in E to 1e-14, four random starts all reach R_d.

### Theorem 3 (steady stirred flows, class A+). Exact for a net at weak coupling.
*Two steady flows with the same net, losses and pair averages of the stirring (at all times) can have different energies. A rule told only those pair averages misses one of them by at least half the difference.*
Proof. One trio, dx_a/dt = c A_a x_b x_c - n_a x_a + kicks. Kicks come at rate r with sizes (±g1, ±g2, ±g3), all sign triples with product s equally likely. The pair averages of the kicks don't depend on s; their triple average is s r g1 g2 g3. Then T = <x1 x2 x3> = s r g1 g2 g3 /(n1+n2+n3) + O(c), and n_a (E_a - F_a) = c A_a T. Hence

    E_a(s=+1) - E_a(s=-1) = 2 c A_a r g1 g2 g3 / [ n_a (n1+n2+n3) ] + O(c³)       QED

*Check* (`skew_stir.log`): formula 0.100, 0.100, -0.200; measured 0.095, 0.095, -0.189 (noise about 0.01).
*Limit.* Empty for unforced flow between walls: there is no stirring to hide anything in.

### Theorem 4 (steady sheared nets, class C). Exact.
**Net, built like a wall flow:** u and v belong to one plan wave k and are linked by the mean shear S. Two chains of swirls lead from u to v, through plan waves k+p, k+p+q, k+q and k+p', k+p'+q', k+q'. The stirrers p, q, p', q' have fixed size and independent random phases. Each link is one trio. With phases absorbed (coupling times stirrer size = P on every link, loss n):

    u' = -n u + P (A1 + B1) - S v        A1' = -n A1 - P u + P A2      A2' = -n A2 - P A1 + P A3      A3' = -n A3 - P A2 + s1 P v
    v' = -n v - P (s1 A3 + s2 B3)        B1, B2, B3 the same with s2       S' = f - nu S + <u v>

s1, s2 = ±1 are the products of the trio signs along each chain. Energy holds trio by trio.
*Statement.* All squares, losses, feeding, L and stirrer averages (two-time ones too) are the same for the four sign choices. But:

    s1 = -s2      every start ends laminar:  S = f/nu
    s1 = s2 = -1  a steady turbulent state:  S = S_c = n (n² + 2P²)(n² + 4P²) / (2 P⁴)   ( -> 4n for strong stirrers), if f/nu > S_c

*So a class C rule that names one answer misses ln S on one of the two by at least (1/2) ln( f / (nu S_c) ), which has no upper limit. It can't even tell whether the flow is turbulent.*
Proof, laminar twin. Use sums a_i and differences d_i of the two chains. u couples to a_1 only and v to d_3 only. The set {v, d_1, d_2, d_3} is closed, S doesn't enter it, and the couplings do no work, so its energy falls as exp(-2nt). Total energy keeps S bounded, so u and the a_i, driven only by S v, also die. Then S -> f/nu.
Proof, turbulent twin. Now u and v both couple to the sums: one chain with end links sqrt2 P. The growth rate l - n solves l (l² + 2P²)(l² + 4P²) = 2 P⁴ S. A steady state with motion is l = n, which is S_c. The strength follows from <uv> = nu S_c - f < 0. QED
*Why class C can't see it.* Pair averages vanish between different plan waves, so in every second-order term the two couplings belong to the same trio.
*Check* (`wall_net.log`): S_c = 7.5 against 7.50000 from two starts; mixed signs give 50 = f/nu; growth -1 at S up to 1e4. That S_c is a stable end state is shown by numbers, not proved. The fourth choice, s1 = s2 = +1, swings about 11.35.

**How much is left when stirrers forget** (phases wander at rate D, second moments exact, P = 1, spread over all sign choices):

| P/D (push x memory) | 100 | 10 | 3.3 | 1 | 0.33 | 0.1 | 0.01 |
|---|---|---|---|---|---|---|---|
| half-spread of ln S_c | 1.20 | 0.63 | 0.37 | **0.15** | 0.10 | 0.04 | 0.005 |

So "strangers" is exact for stirrers that forget at once and empty for frozen ones. At a push of about one per memory, where like-sized swirls sit, it costs about 15% **in this net**.

### Proposition 5: squares plus the renaming rule give the sign back. Exact for one inner wave per channel.
For four waves the rule reads X + Y + Z = 0, X, Y, Z the three two-trio products with their wave numbers. Then

    X Y = ( Z² - X² - Y² ) / 2

The left side carries the ring's sign, the right side only squares. (The identity is in the rings judge's report; the use is mine.) So two nets that both obey the renaming rule and share all squares have the same ring signs, where X, Y, Z aren't zero.
**This is what the twins don't share with the fluid.** With both spins on the inner wave, X² holds a product of two different trios, so the fluid needs more than squares here. *Open.*

## 5. The floor between walls: which step stops it
For the true wall flow and its sign-changed relatives the floor would be (1/2)|ln(kappa_1/kappa_2)|, and the same for stress or friction. Missing: a proof that the slopes differ at all. T4 gives it on nets; for the fluid only a computation would. And by P5 it would bind only rules that never use the fluid's own signs.

## 6. What a successful equation must add
**Any class.** By (**), energy and momentum already fix the strength and the whole mean flow once the *shape* is known: the profile rho(y) and the one number e^.

    E = nu [ - ∫ rho U'_lam dy - e^ ] / ∫ (rho - rho_m)² dy ,       U' = U'_lam + E (rho - rho_m)/nu

So the added premise is a statement that fixes R^ without solving the swirls, and that names the turbulent state, since R = 0 always passes too. Testable: any proposed shape can be put in (**).
**Squares-only rules** must add one of two:
- *Strangers:* true signs give the same settled triple average as the mean over random signs, T_t(true) = mean over e of e_t T_t(e), for every trio. Testable: the planned twin box, or P/D measured for like-sized swirls.
- *The fluid's own signs:* the derivation uses X+Y+Z = 0 at a named line. Testable on paper: change one trio's sign; that line must break.

## 7. Weakest point of each, and what refutes it
| | Weakest point | Refuted by |
|---|---|---|
| T1 | the reversed state is a start nobody meets in a steady flow | an N even in u' (there is none) |
| T2 | R^ is the answer itself; it proves "can't exclude", not "can find". Which steady state is "true" is put in by hand | two plane flows with the same d that must both be answered: then the rule must also read which R it is near |
| L2 | analytic continuation; the full fluid needs smoothness | a finite net where R(t) isn't analytic |
| T3 | small coupling, one trio; nothing for unforced walls | - |
| T4 | a net with 8 swirls, made-up couplings, and frozen stirrers. Full cancelling needs the two chains exactly equal. I didn't show that real wave vectors give such couplings, and **neither twin is claimed to obey the renaming rule** | a second-order term that holds two different trios for this net |
| P5 | one inner wave per channel, not both spins | - |

## 8. All forms tried: 11
1. Any function, no rule exists: **false** (T2). 2. Steady twins with the same R and U: **impossible** (L1). 3. Any function, all starts: holds (T1). 4. Two-time twins kept apart by a hidden force: collapses, the force shows in <f u^H>. 5. Two-time, any function: **false** (L2). 6. Skewed stirring: holds (T3).
7. Four swirls, ring of four links, u-2-v and u-4-v (`net_twins.py`): laminar against S = 2n + n³/(2P²), and there the living twin is the one whose stirrers commute, as the renaming rule asks. **Dropped as main proof:** pair equations see its sign through <x2 x4> and <uv>, which hold two trios at once.
8. One chain of four: holds, but the spread is only 1.33 to 2.85 in S. 9. Two chains: holds (T4). 10. Squares plus renaming: proof collapses (P5). 11. A limit from computing cost or undecidability: PARKED; it says nothing for three-parameter plane flows, and a direct simulation is itself a procedure with nothing fitted.

## 9. Archive and literature
**Searched in Results, derivations, ledger, ideas, judge, prior art:** no-go, impossib, two states with the same, same averages, exists function, tautolog, plaquette/cage/interfer, random coupling, skewed stirring, select turbulence, Hohenberg/density functional, inverse problem, undecid, analytic continuation.
**Hits:** `judge/phase_import_notes_audit.md` line 58 (no closure on instantaneous averages is exact by the equations alone; transient states): T1 is its short proof with a floor. "Two states with the same R can have different sources" (rival_and_renew). Ansgar's half-spread and twins; Mathilde's sign test; the rings judge's XY identity. No hit for an exact rule built on purpose, L1 as a limit on twins, skewed stirring, or a laminar/turbulent sign pair.
**Published (search summaries only, nothing read in full; the plasma paper's abstract page was read):**
- [Exact fluid closure exists for a collisionless plasma, by density functional theory](https://arxiv.org/abs/1912.06549v2): the same spirit as T2, no recipe either.
- [Langford & Moser 1999](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/optimal-les-formulations-for-isotropic-turbulence/70E8F0564EADC6DB0DBA1CF2450A791F): the ideal model is a conditional average; right statistics, imperfect moment by moment. Nearest to T1 and T2 together.
- [Vidal, Mosseri & Doucot 1998](https://arxiv.org/abs/cond-mat/9806068): paths that cancel at half a flux quantum; the mechanism of T4.
- [Kraichnan review](https://arxiv.org/abs/1011.2383): pair theory (DIA) is exact for randomly coupled copies. So DIA's miss on a true flow is the whole gap between true and random couplings, not half (my inference).
- [Korda, Henrion & Mezic](https://arxiv.org/abs/1807.08956), [Tobasco, Goluskin & Doering](https://arxiv.org/abs/1705.07096): steady averages bounded by convex programs, nothing fitted. A possible way to get R^; the choice of the turbulent state stays open.
- [Friedrich](https://arxiv.org/abs/1508.06962): the endless list of moment equations need not have one answer.
I found no impossibility theorem for turbulence closures. That is seven searches, no novelty claim.

## 10. For the lab book
Question: can pair averages be ruled out? Outcome (`HINT`): not by any argument about what they contain, since steady R and U fix N. Only the way of deriving can be ruled out, and only for rules that must hold for signs the fluid doesn't have. Broke on: my first ring net, whose sign pair equations can see between walls. Taught: check that the twins are invisible *with* the averages that shear creates. Unsure: P5 with both spins; P/D for real like-sized swirls.
**Disagreement with the brief.** "Is there a rule N[R,U]?" has the answer yes, and it helps nobody. The question that saves months is "what fixes the shape R^ without solving the swirls?".
**Not checked:** T2 on the true L (checked on a stand-in; the proof uses only its energy law); a wave-vector realisation of T4; both spins in P5; form 1c line by line; papers in full. No flow simulated, no wall closure solved, no benchmark row used.
