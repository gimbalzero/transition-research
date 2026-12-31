JUDGE REPORT  mode=DERIVATION  item=round four, claims A to F  commit=12911e5  (Ambrose, 2026-12-25)

| Claim | Verdict | What decides it |
|---|---|---|
| A. Family 1A, slope not fixed by the table's laws | SOUND WITH LIMITS | algebra right; true for the listed laws only. One further exact law (slow carrying) fixes c = 1, and 1B doesn't close that gap for the log slope |
| B. Budget of fluid above each momentum level | SOUND | exact; only the words "no stirring in it" say too much |
| C1. Steady identities can't select turbulence | SOUND WITH LIMITS | exact for raw averages; realisability is no escape, stability only a partial one |
| C2. Number of solutions n >= exp(Lambda T) | SOUND WITH LIMITS | bound as worded fails when visit lengths vary; it doesn't bound what the mean profile needs |
| D. Growth per strength is zero, excludes zero and mixtures | SOUND WITH LIMITS | "lasting" is put in, so zero is excluded by the premise; mixtures of two lasting motions pass |
| E. Shear gives no net streamwise vorticity; reversed twin | SOUND WITH LIMITS | exact, also with no-slip walls, for the instant inviscid rate; "which vortex lives" isn't shown |
| F1. Noise strength drops out of one-time averages | SOUND WITH LIMITS | exact as an equivalence; "only V counts" is false: V alone doesn't fix f |
| F2. Height plus two variables can't do it | UNSOUND as a general limit | holds for bins of local wave size and direction under every gradient; fails for a given steady mean |

Checks: my own `check_ambrose.py` / `check_ambrose.log` (seconds, made-up fields). The five card scripts re-run and match their logs exactly. Marks: [decides], [limits], [minor].

## A. Mathilde, candidate 1
**Rederived.** With w = c u' the fluctuation equation becomes the real one in the same U; the mean becomes nu c² U' - <w_x w_y> = c² (total stress). In the log layer the w flow has friction speed c u_tau, so kappa(c) = kappa/c.
Without walls and mean, loss scales as c² and energy as c²: Ko c^(-2/3). -uv/k at given S k/eps is exactly unchanged. Energy and helicity hold trio by trio (1e-17, c = 1.7).
1. [limits] "Same U" hides that the mean then feels viscosity c² nu and the fluctuations nu. So kappa/c needs: the log slope exists, doesn't depend on the viscous layer **or on the outer layer**, and turbulence lasts at c Re_tau. True only for fixed c at high speed. The card states the first part only.
2. [decides] **Yes, breaking whole carrying weakens the conclusion.** In 1A slow carrying pins the one free number: c = 1. So 1A shows independence from the table's laws, not from "table + slow large swirls carry small ones exactly". Any derivation that uses the latter is untouched.
3. [decides] **1B repairs this only in part.** Its laws hold without walls, slow carrying included (92 times falling, reproduced). But its settled box constant isn't shown to differ, and it has no wall form, so nothing follows for the log slope. The first transfer times W² is right, but is an initial value.
4. [limits] The proof bites only on derivations that never use the *strength* of the fluctuation coupling. A closure that contains it squared can answer correctly to c. So limb (i) excludes arguments from symmetry and invariants alone, not closures.
5. **Renaming identity: correct.** I get it from curl(a x b) as the commutator of two flows and curl phi_m = m phi_m; it is the card's formula after relabelling (real basis, or conjugate labels; no net uniform flow among the labels). 1A breaks it (9e-2 against 2e-16) as soon as mean and fluctuations mix.
6. [limits] "What does single out the real equations" isn't proved, as the card half admits, and is false for the identity alone. In two dimensions the weight sin(eA)/(eA), A the trio's area, satisfies it exactly and keeps energy and enstrophy (1e-15; Zeitlin's sine bracket, known). It tends to 1 for oblong trios.
   Only the ban on a built-in size (e) removes it. A common c also passes the identity.
7. [limits] **Sign test: fair as a test of the argument, not of the answer.** Closures whose terms are products of couplings of one trio don't change when that trio's sign flips; so nothing in them knows the signs. But a closure may still give the right number for the true signs and wrong ones for others. "Can't be *shown* right from squares alone" holds; "can't be right" doesn't.
   Two more cautions: flipping every trio that holds one wave is mere renaming of that wave; and flips that reach oblong trios break slow carrying, so a closure built on it isn't fairly tested by them. Different settled answers are not shown (4th derivative only, eight unknowns).
8. [minor] "Any other power means a size entered by hand": another power shows broken rescaling; the cause can differ. The ring value 3/2 belongs to su(3) with equal inertias, not to fluid. The sum of sensitivities -1 needs item 1 and smooth dependence on W.

**May be claimed:** "Momentum balance, energy, helicity, uniform carrying, scaling, turning, no slip, the laminar limit and exact linear response don't determine the log slope: a one-parameter family keeps them all and has slope constant kappa/c, if the log slope is independent of the viscous and outer layers. The family breaks carrying by slow large swirls."
**May not:** that all exact laws leave the slope free; that 1B extends the result to walls or has a changed constant; that the identity singles out the fluid equations; that squares-only closures must be wrong.
**Known** (from my knowledge): the rescaling is standard; weighted trios: Sahoo, Alexakis & Biferale; closures blind to signs as answers of random-coupling models: Kraichnan 1961; Lie structure: Arnold. The slope form kappa/c I haven't met.

## B. Mathilde, 3A
**Rederived.** With rotation about the span, dM/dt = G - dp'/dx + nu lap M, since the Coriolis part cancels 2 Omega v. Multiply by "1 where M > m" and average: carrying vanishes (no divergence, no flow through walls), diffusion gives -nu × surface integral of |grad M|, which is -Chi(m). Smooth-step check: carrying 1e-7, diffusion against loss equal to six digits. 3B is right, and its solvability is the derivative of 3A in m.
- *Backflow:* without rotation and with M = 0 at both walls, for m < 0 the budget is G F_< + Chi = (integral of dp'/dx over M < m). Without x-variation the right side is zero, so F_< = 0. Correct (it is the maximum principle).
- *Couette:* right for G = 0, no x-variation and no rotation; with rotation the constant is the wall flux of M, tau_w - 2 nu Omega.
1. [limits] "Each level has its own budget, with no stirring in it" says too much: stirring enters through dp'/dx and through |grad M|. Only the carrying term is absent.
2. [limits] Conditions to state: statistically steady; m above **both** wall values of M (otherwise a wall flux is added); almost every m; two plane walls.
3. [minor] It has one equation for F, the pressure pull and Chi at each m. It is an identity: laminar flow and mixtures satisfy it (claim C).

**May be claimed:** the law as displayed with these conditions; "without variation along the stream, no steady backflow in a non-rotating channel; any steady backflow is paid for by the streamwise pressure pull averaged over the backward-moving fluid."
**May not:** that the momentum distribution is independent of stirring, or that this closes anything. **Known:** method well known (truncated energy laws; Winters & D'Asaro; Nakamura; Lundgren/Pope). With pressure for u in a channel: I don't recall a source.

## C. Konrad's A and B, Ignatius' R1
**Rederived.** Each identity is <L A> = 0, L the rate of change along the equations. It is linear in the probability, and true for every steady probability. Laminar flow, wave (averaged over position) and turbulence are such; so are all weighted sums. No list of them removes laminar flow. **Correct, any order.**
1. [limits] Condition only Ignatius states: raw averages. Written about a mean taken as sharp, the equations are quadratic in the averages; then mixtures fail (and single waves too, if far places must be independent), **but laminar flow still passes**. So "no selection" stands, by laminar flow alone.
2. [decides] **Escapes.** *Realisability: no.* It holds for every real state and mixture (Ignatius right). *Inequalities* true for all steady states: no; they only cut the allowed set, and yield bounds. Konrad's "not covered: where the choice must come from" is too generous here. An inequality or optimum that laminar flow violates does select, but is an added premise.
   *Stability: partly.* It can remove unstable waves. It can't remove laminar flow where that is stable: a pipe at every speed as far as known, a plane channel up to a finite speed. Also "disorder = sum of positive growth rates" holds there as 0 = 0. "Turbulence lasts" or "small steady agitation decides" are premises, not identities.
3. [limits] Several turbulent steady states, or none that lasts for ever in a small box, aren't excluded; "the turbulent answer" assumes there is one.
4. [decides] **Konrad's bound, first wrong step: "disorder is at most ln(n)/T".** It counts which solution comes next, not how long a visit lasts. Two solutions, visits of 4 steps plus a random rest: 0.416 against "at most" 0.173. Right if visit lengths follow from the sequence of labels, or are counted as labels.
5. [limits] The exact part: a fixed-weight sum over finitely many repeating solutions has zero disorder, so it never *equals* a chaotic average. But it can come close with few: one repeating orbit of the card's own map, length 20000, gives 0.4997 for 1/2 and 0.3325 for 1/3. The cost sits in the orbit's length, not in the number. So exp(Lambda T) counts pieces of length T, and isn't "the number of solutions needed" for a mean profile.
6. [limits] Re_tau³ is an order-of-size estimate; the powers follow from its stated assumptions. It concerns the joint state of the whole flow. Averages over one patch don't need it (the card's escapes i and ii).

**May be claimed:** "No collection of raw steady averaged identities, of any order, with realisability added, excludes laminar flow or mixtures; selecting turbulence takes a further premise." And: "A switching model with n solutions, visit lengths of at least T fixed by the labels, that has the flow's full disorder needs n >= exp(Lambda T)."
**May not:** "no finite set of solutions can give the mean flow"; "stability selects turbulence". **Known:** steady probabilities form a convex set; zero disorder of repeating orbits; close approach by orbits (Bowen, Sigmund): textbook. That such lists give bounds: Tobasco, Goluskin & Doering.

## D. Ignatius, R2 and R3
**Rederived.** If E stays between positive bounds, ln E is bounded and its mean rate is zero. Exact. It is enough that ln E has a finite steady average.
1. [decides] Zero strength is excluded by the premise "lasts", not by the identity. At E = 0 the growth per strength is 0/0; it gets a value only as the growth rate of a small added disturbance. It then differs from zero only if laminar flow isn't neutral.
2. [decides] **"Excludes mixtures" holds only for mixtures with the zero state.** Two lasting motions have zero each, hence zero in any mixture, with any transport in between. A steady wave passes as well. So it doesn't select turbulence among lasting motions. **First wrong step: "so a mixture fails too", said without this limit.**
3. **When is it only the energy balance?** With g = growth per strength, energy says <gE> = 0, R2 says <g> = 0. The same statement exactly when g and E are uncorrelated: E sharp (whole plane), g constant, or births as in R3. The Gaussian case is right (kick on ln E averages F/E; checked).
4. [limits] Otherwise it is a new relation, but it brings new unknowns, <(exchange)/E>. The hand example closes because its growth depends on U only.

**May be claimed:** "For a motion whose strength stays above a positive bound, mean growth per strength is zero; this is independent of the energy balance only if growth and strength are correlated, and it rejects any admixture of a non-neutral laminar state."
**May not:** that it derives survival, rejects all mixtures, or picks the turbulent state. **Known:** yes, as zero invasion exponent / averaging property (Hofbauer & Sigmund), and in Farrell & Ioannou's work, as the card says.

## E. Sibylla, F2 and F3
**Rederived.** Integrate the cross-flow equations over x: U d/dx vanishes and U'v stands only in the u equation. So U(y) drops out of the x-integrated streamwise vorticity **at every (y,z)**; mirror symmetry isn't needed for that. It is needed for the form - ∫ v dw/dz on the plane. The x-integrated pressure doesn't contain U either, so viscosity and walls don't bring it back.
1. **Walls: yes, with no slip.** Symbolic check between two walls: rate = updraft term, no S. With slip (truly inviscid) walls the shear still drops out, but the updraft formula is incomplete: a wall term ∫ w dv/dy is missing (rate 1.361; card's term -0.733; wall term 2.094).
2. [limits] The viscous wall term isn't just "loss": it equals the spanwise pressure difference along the wall, driven by the vortex, and can have either sign.
3. [limits] "Its own updraft does" means *can*, with either sign, and only with variation along the stream. The rate is for one instant and summed over x. Locally shear does stretch legs, and it changes the motion that does the feeding later.
4. [limits] The reversed twin: same pair averages, same quadratic rate, opposite vorticity. Correct for the inviscid rate; the viscous part changes sign with the vortex. So "one fed, one drained at the same rate" is about net streamwise vorticity only. Both take the *same* energy from the mean shear. "Pair averages can't see which vortex **lives**" isn't shown.

**May be claimed:** "At given disturbance, plane shear contributes nothing to the x-integrated streamwise vorticity; what a mirror-symmetric vortex gains inviscidly is - ∫ v dw/dz at its symmetry plane, the same for a disturbance and its reverse, though pair averages are equal."
**May not:** that shear is irrelevant to a vortex's life, or anything on survival. **Known:** the x-averaged fact is well known; the half-space form I haven't met, but it is one integration by parts.

## F. Evander
**F1.** Exact: div(V f) = 0 with V = <dq/dt | q>; a noisy model with drift V + div(D f)/f has the same f, any D.
1. [decides] The drift contains f, so D is hidden only because f is already known. Hold the drift fixed and D matters. **First wrong step: "Only V counts".** With one variable, V f = 0, so V = 0 for *every* f: V says nothing. With several, f is fixed by V only if V's paths mix all of the space; otherwise many f share one V. Noise of any strength would remove that freedom, and is then no longer idle.
- **May be claimed:** "The one-time distribution doesn't reveal a noise strength; each D has a drift that gives it." **May not:** that a closure needs no noise, or that finding V finds f. **Known:** well known (Lundgren, Pope; probability-current form in Risken).

**F2.** The core fact is right: two states with the same averages per size and per angle to the wall normal can have different stress a moment later (same six averages; rate of uv -0.40 and -0.01 in unit shear).
2. [decides] **First wrong step: from "turning needs two angles" to "no state on height plus two variables".** Kept variables need not be angles. For one given steady mean, keep s(y, |K|, tau): the stress that waves of plan wave number K will have after a time tau. It obeys ds/dt = ds/dtau, for every start state, and knows a size: height plus two (check 3e-15). As a closure it is of little use, but the statement excluded it.
3. [limits] What survives needs "for every gradient, by one rule that doesn't know the mean", and labels that are local bins of wave number. Smooth labels then can't merge two directions, as some gradient tells them apart (my argument, not a full proof). The card itself limits it to states in general, not to those a solve makes.
- **May be claimed:** "Averages sorted by height, size and one direction angle don't determine the next change of stress under every shear." **May not:** an impossibility of steady equations in height plus two variables. **Known:** yes, for structure-based and one-point models of rapid distortion (Reynolds & Kassinos; Cambon).

## Taken together: what the sound parts require of an equation for the mean flow with nothing fitted
1. It must use an exact fact beyond conservation, symmetry, no slip and linear response, because those leave the slope free (A).
2. That fact must feel how strong fluctuation acts on fluctuation. Scaling that strength by c must return kappa/c, under A's conditions.
3. If it sees couplings only as squares, its justification must bring in the true signs elsewhere; else it holds equally for other motions.
4. It must state a premise that picks the lasting turbulent state. No identity, and no realisability condition, does so (C); stability can't where laminar flow is stable.
5. If that premise is "the motion lasts", it must say which motion, and what separates one lasting motion from another (D).
6. It must carry something odd under reversal of the disturbance, or say why that isn't needed for the mean (E, sign test).
7. New exact budgets count only if they bring fewer unknowns than relations; B and D as they stand don't.
8. Steady form and few variables aren't excluded by anything shown here (F). Nothing here shows that such an equation exists either.

NOT CHECKED: papers cited; novelty (from my knowledge only); 1B's settled constant; candidates and forms not named in A to F; cost figures; Konrad's Results C and D; curved, pipe and jet versions of B.
