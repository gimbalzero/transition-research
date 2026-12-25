# Swirls that live on a changing shear, not on noise (Evander, round 4, second set, 2026-12-25; paper, unjudged, screen-grade)

**First core, noted before reading:** keep the distribution of a few amplitudes, not pair averages; every drain and its random kick are one exchange, so the kick is paid by the partner's energy. (The best form below went further: it needs no kick at all.)

**What replaces temperature? My answer: nothing has to.** Two steps.
1. *For steady one-time averages the noise strength is not a physical quantity (exact).* Follow any few variables q of the flow. Their steady distribution f obeys div_q(V f) = 0 with V(q) = average of dq/dt over all flows that share q.
   No noise appears. A model with noise of any strength D >= 0 and drift V + div(D f)/f has the same f. Only V counts. (Noise does matter for two-time averages and for responses.) Known in other words: the one-time equations of Lundgren and Monin.
2. *So ask for V, not for a temperature.* A small swirl gets its energy from the shear it sits in. That shear is the mean plus what all larger swirls add. The larger swirls' own strength is the only "temperature", and they are drained by exactly what the small ones take.

## A limit on the wish (argument, conditions stated)
*Wanted: unknowns on height and at most two more variables. Shown: such a state can't both carry the exact linear motion for EVERY state and know sizes.*
Turning and stretching of a swirl by a uniform gradient depend on its direction (two angles). The hand-over between sizes needs the size: with height that is four. Squeeze the direction out and two states share all kept numbers but have different stress a moment later.
**Way out used here:** the full pair average R isn't an unknown but is *computed* from fewer unknowns by a linear steady solve. The free unknowns then stand on height and size. The limit binds states in general, not the states such a solve can make.

# Three cores

## Core 1 (best). A swirl lives because the shear it sits in keeps changing
*Physical claim.* Smaller swirls have no source of their own. They live on differences between the patches of larger motion they pass through, each a shear of its own strength and direction. Their strength settles where one swirl leaves, on average, exactly one like it. Shears that feed them too well are eaten by them.
Picture: a reactor at criticality. The power isn't set by a source but by "one neutron makes one neutron".
- **Form 1W, "walk in size"** (walls, layers, jets): the label is the whole shear profile a swirl sits in. Worked out below.
- **Form 1G, full gradient** (box, no preferred plane): the label is the 3x3 gradient G of all larger motion at the swirl's place. Going down in size, G is a random walk whose step is the energy of the next shell. Swirl energy moves in wave space by dk/dt = -(U'+G)^T k,
  so it also changes size and direction. Drag on a shell = response of the smaller ones' stress to G. **PARKED:** missing a reliable solve in 3 + 8 dimensions. Without the drag and with chosen noise this is close to Laval, Dubrulle & Nazarenko.

## Core 2. Strong trios saturate
*Physical claim.* Pair averages treat each trio of swirls as a weak push. Real trios of like size are strong: they swap energy back and forth and hand over less than a weak push would. What is lost is the locked phase of the trio.
- **Form 2a:** one trio followed exactly, plus surroundings that drain and kick each member as the trio itself does on average (a tree without loops). Steady distribution over 3 energies and 1 phase: solved once, a table for all flows.
- **Form 2b:** pair equations with each trio's push replaced by its saturated value, push/(1 + push x life), averaged over the exponential spread of the third member's energy.
- **PARKED. Missing number:** how many trios one swirl has, that is, how wide a swirl is in wave space. I can't derive it. In an endless box plain waves make each trio infinitely weak.

## Core 3. Momentum transport is a steady loop in the plane of height and speed
*Physical claim.* Slow fluid rises, is sped up, sinks, is slowed: one closed circulation.
- **Form 3a:** f(y; u). The steady flow of probability in the (y,u) plane has no divergence, so it has a stream function psi, and **-<uv> = integral of psi over u, exactly.** With the average forces at given (y,u) known, f and psi follow.
- **Form 3b:** f(y; u,v), height plus two, the same with v kept, so that pressure's gift to v is seen.
- **PARKED. Missing:** the average pressure and viscous force at given (u,v). Published closures use a fitted return rate and a size equation there.

# Form 1W worked out

**Notation.** Plane walls first. K = (kx,kz) a wave along the wall, kappa = |K|. V(y) = (Vx,Vz) the profile of everything with smaller wave number than kappa, at the swirl's place. Hence V = U at the largest size.
L(K;V) = exact linear operator about V: viscosity, pressure, no-slip, rotation (as 2 Omega x u). R_K[V](y,y') = average of u u^H over all places with label V. <..|V_j> = average over all that lies below level j, given the label at j.

    (1) mean:       nu U'' + d/dy T_0[U] + force = 0
    (2) walk:       V_{kappa+dk} = V_kappa + dV,   dV Gaussian, mean zero, covariance H = along-wall part of the shell sum of R_K[V_kappa]
    (3) swirls:     0 = (L + C) R + R (L + C)^H + X[R]
    (4) drag:       (C u)(y) = d/dy ∫ (dT_kappa[V](y)/dV(y')) u_along(y') dy',      T_kappa[V](y) = - sum over waves beyond kappa of <u_along v* | V_kappa = V>
    (5) redraw:     X[R] = sum over larger levels j of   -c_j R + c_j <c_j R | V_{j-1}> / <c_j | V_{j-1}>,     c_j = r_j - r_{j-1} >= 0
    (6) clock:      r_j(y|V) = (energy handed on by shell j at y, given V) / (2 x energy of shell j at y),  negative values set to 0
    (7) strength:   for every K:  strength a_K >= 0,  gain_K <= 1,  a_K (gain_K - 1) = 0

*In words.* (2) Go from large to small; each size adds its shear at random, as strong as that size is. (3) In each shear the swirl moves exactly linearly and is slowed by smaller ones. (5) Now and then the shear is replaced; the swirls stay and find themselves in another one.
(6) A shear fades as fast as its energy is handed on. (7) Equation (3) has no source, so it only has an answer if the gain per life is one.
With r depending on height, X acts as rho R rho and -(rho² R + R rho²)/2, rho the square root of c_j kept inside the fields without divergence and slip. That keeps R possible and the energy at zero.

**Count.** U: (1). R up to a strength per K: (3). Strengths: (7), one condition each. H, C, T, r: defined from R. As many conditions as unknowns; that a solution exists or is unique is not shown.
**Free unknowns:** U(y) and a strength per size and direction. The rest is slaved. The label is averaged by random *paths in size*, as in neutron transport: no path is followed in time.

### Exact
1. The mean equation; viscosity, pressure, no-slip, rotation and shear in L. Work on a swirl = -uv . dV/dy (checked, 3e-13).
2. **Energy, by name of the payer.** What the smaller ones gain from a shell's shear equals what (4) takes from that shell: an identity for a Gaussian step (integration by parts). Checked: gain over loss - 1 = 6e-2, 1.4e-2, 3.4e-3 when the step halves twice, so it closes as step². Redraw moves no energy on average.
3. Uniform carrying is a pure phase (2e-11). A larger swirl enters by its shear only: at fixed energy, 10 times larger means 10 times weaker away from walls.
4. R never negative (redraw is a mixture with weights >= 0). Correlation of a shell's shear falls as e^{-r s}.
5. Given (2), noise strength is not chosen: it is the energy of the next shell.
6. Motion uniform along the stream only: its cross-flow energy is only swapped among itself, viscosity takes it, so it dies, as it must.

### Assumed (5)
- **A1. A swirl sees each larger one as uniform along the wall**, as a changed profile; the larger one's v and plan gradients are dropped. Near a wall their size is (kappa_large/kappa_small): small for far sizes, **about 1 for neighbours.** No small number.
- **A2. Shells are independent given the larger ones** (Gaussian step). True for a thin shell of many unrelated waves.
- **A3. The smaller ones slow a swirl by their average answer to its shear;** the scatter of that answer (a kick back up) is dropped. No energy is lost by this, but large motion gets no push from small.
- **A4. A shear lasts as long as its energy** (6), and is then redrawn with all that lives inside it.
- **A5. c_j >= 0:** smaller means faster fading. If it fails, the running maximum is used.
### Choices (2) and missing numbers (0 in 1W)
- *Border at equal size:* 1. Each pair of sizes is counted once; above or below 1 pairs are lost or counted twice. Moved by 1.5, the neighbours' share moves at first order: I expect a clear effect.
- *Factor 2 in (6):* fixed by matching amplitude memory to energy loss. A clock 1.5 faster gives swirls shorter lives and less gain.
- Paths, shells, functions in y: numerics with a limit.

### Limits
- **Laminar:** strength 0 always solves (7). At strong viscosity gain < 1 and nothing else does.
- **y³:** R is built from fields with no slip and no divergence, so uv falls at least as y³. The clock (6) counts only the energy handed on, about y³/y², so it goes to 0 at the wall instead of to infinity.
- **Zero mean shear, unequal walls, moving walls:** the label still has shear there, so exchange doesn't stop where the mean stress is zero. No "which wall owns it".
- **Turning mean:** the label is a vector; no "streamwise" is used. **Rotation:** Coriolis acts in L on every swirl, small and large; it does no work. **Curved channel, pipe:** L in cylinder coordinates, label = V(r).
- **Jet, wake:** same in widening coordinates; planes parallel to the layer. Swirls die outside, as the label's shear does.
- **Box without mean flow: no answer in 1W** (no plane is singled out); 1G is needed. So is any 2-D or 3-D field away from thin layers. Two forms are not yet one equation (R11 open).

## What it carries that pair averages lose
**By hand.** A stirrer of strength a swaps energy between two modes that each lose at rate g. The share handed over is s/(1+s), s = a²/g². It saturates, so the spread of a matters, at the same <a²>:

| <a²>/g² | 1 | 4 | 16 |
|---|---|---|---|
| steady stirrer | 0.500 | 0.800 | 0.941 |
| stirrer with Gaussian spread | 0.344 | 0.562 | 0.741 |

Averages knowing the label get both right; pair averages see one <a²>. This is the kind of gap found in our stirrer test (5.19 against 2.26); I don't claim these numbers explain it.
**Strength without noise, by hand.** Swirl loses g, shear stretches it at +s or -s with equal chance, redrawn at rate r. Gain = 1 at s² = g (r + 2g)/2. The average stretching is zero, yet swirls live, and s is fixed. Pair averages with mean stretching 0 say they die.

**Test on made-up shears** (one wave, one label level, given shear 1 in a gap, random added profiles; no mean flow solved; `eaten.py`, `eaten2.py`):
- *With a fixed clock the form breaks:* some draws let swirls grow for ever, the average is infinite. **That first version failed in my hands.** Repair inside the core: the clock depends on the label (6): a shear is eaten at the rate it feeds.
- *Repaired:* every draw is finite. Starts of 1e-4 and 1e-1 end at the same strength: 1.70 and 1.70; 4.47 and 4.47; 23.2 and 23.2. The fourth case (97 and 96) was still rising after 60 passes: not settled. **So a definite strength comes out with no source and no noise.**
- *Controls:* 100 times the viscosity: dies. Variation 0.01: dies.
- **Against me:** swirls lived only where at least one draw grows by itself (1 of 16). Another set of 16 draws with none: dies. 32 draws instead of 16: 1.05 instead of 1.70. So in this test rare draws carry the life, and "changing shear alone keeps them alive" was **not** seen with the label-dependent clock.
- This shows nothing for the full tower of sizes, the drag (4), or walls with a solved mean.

## Cost, Re_tau 180
200 paths x 10 sizes x 12 directions x 60 passes x 29 clock tries = 4e7 small matrix solves. Measured about 2e-4 s each at 40 functions; 3.5e-4 s assumed at 48: **4 core hours, with drag and tower about 10; range 4 to 40.** The rare draws push to the upper end.
Growth: sizes as ln Re, functions per wave as ln Re, solve as their cube: (ln Re_tau)^4, which acts like power 0.6 between 180 and 5000. The marks' line there is about 10. **On the line, not far below it.** Nothing is stepped in time.

## What I expect, in words
Log layer: the form has no length of its own between viscosity and gap, so one is allowed. Its slope I don't know; A1 is the same kind of cut as in the restricted model, so an error of that kind is possible. Weak shear: small swirls carry momentum through turned labels; I expect too little. Box constant: no answer in 1W.
**Surprise.** Keep the mean profile as it is, but iron out the shear differences made by larger swirls: the smaller ones die, though the mean would seem to feed them. Second: at each size and height only the best-growing direction (and its mirror image) survives, because nothing in 1W turns waves. Real spectra are broad.

## What would kill
- **The form:** no solution of (7) other than 0 at high speed; or strengths that keep moving with the number of paths; or stress of the wrong sign in plain shear.
- **The core:** in the exact equations, small swirls keep their strength when the larger motion's shear differences are held out and the mean is kept.
- **Core 2:** exact trios as strong as in the flow hand over as much as the weak-push value. **Core 3** is an identity; only its closures can die.

**Weakest point.** A1. The side-to-side shear of a streak, which near walls makes streaks break up into new swirls, is dropped, and it is as large as what is kept for swirls of like size. Next: rare draws; one direction per size.

## Failed or dropped tries, one line each
- Relative gain from the nonlinear term is fixed exactly by viscosity for every wave, trace(R^-1 N) = 2 nu trace(k²): true, but it follows from the balance itself and is ruled by the smallest swirls. No new condition.
- Fluctuation relation for the work of the shear: exact without viscosity from a chosen start, and the start's distribution is then the hidden temperature. Entropy: not derived, not used.
- Most probable path: needs a noise strength first; step 1 above says that isn't a quantity.
- Label = one number for strength: not enough, since the direction and shape of the shear decide growth.
- Forms tried in all: 1W with fixed clock (broke), 1W, 1G, 2a, 2b, 3a, 3b: seven.

## Who had it before
- **Near:** [Farrell & Ioannou](https://brian-f-farrell.fas.harvard.edu/publications/perturbation-growth-and-structure-time-dependent-flows): growth in time-varying shear; in their S3T work turbulence sits where that growth is zero. Theirs is followed in time and has streaks with side-to-side shear.
- **Near:** [Dubrulle, Laval, Nazarenko & Zaboronski 2004](https://arxiv.org/abs/physics/0304035): small swirls strained by random larger ones, noise given. Nazarenko, Kevlahan & Dubrulle 2000 (Physica D 139): a log law that way.
- **Near:** quasi-steady theory, [Chernyshenko, Marusic & Mathis 2012](https://arxiv.org/abs/1203.3714), Zhang & Chernyshenko 2016: near-wall swirls answer the local wall shear; the larger motion is input there.
- Generalised quasilinear channels ([Hernandez, Yang & Hwang](https://arxiv.org/abs/2108.12395)): one border in size, followed in time. Fokker-Planck in size (Friedrich & Peinke), conditional moments in flames (Klimenko & Bilger), trees of redraws (Derrida & Ruelle), random walk in size (Bond et al., galaxies): from memory.
- Not found in six short searches, read as summaries only: the walk in size with the drag as its exact counterpart, and a clock set by what eats the shear. No prior-art check.
- **In our own record** (searched: Fokker, Langevin, conditional, distribution, large deviation, projection): idea 11 of `v2_ten_ideas_b.md`, "the local law at each instant", dead. It had one given spread, the same in every flow; here the spread comes out size by size. Stirred linear motion (LINSHAPE) had given noise; here there is none.

**Requirements at risk:** R10 and R11 (box, 3-D). E1 to E3 apply, since normal stresses come out. **Seen:** the marks page with its published targets, and our box result; none was used to set anything.
