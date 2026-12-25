# Sibylla: the mean flow as a family of growing vortex loops (2026-12-25, paper, unjudged, screen-grade)

**First core, written before reading the round** (`first_core.txt`): mean shear is held up by finite loops of vorticity; a leg dies only by cancelling with an opposite one;
momentum carried is circulation times swept area; steady balance in height and loop size. **Read after it:** the brief's list; Birgit's `core.md` and `equations.md` (her core is a memory time from the elliptical instability; no overlap).
Checks: `checks.py`, `checks.log` (under 1 s; nothing stepped in time, no flow solved). Marks X exact, A assumption, C choice, M missing.
**Status in one line: core 1 is not finished. One number, the strength of a loop, is missing in the log layer, and the viscous layer and the outer layer are not closed.** By mark 1.2 that is a kill of form 1a as it stands.

## Three facts I would keep even if every form below fails
Loop: head at height h, legs at the wall, circulation G, foot width b. "+" loops have the updraft between the legs, "-" loops the downdraft.

**F1 (X; far from the wall, straight thin legs). A loop's own lift carries vorticity out at G²/2pi, whatever its width or sign.** Rise speed G/(2 pi b), vorticity per length G b, product G²/2pi. A "-" loop dives and carries opposite vorticity down: the same flux.
In the constant-stress part of the layer the net flux is zero to leading order (exact mean balance; Huggins, Eyink). So **loops that only rise can't be steady there: as much must return, by legs closing in on each other.**
Near the wall the closing is exact too: a leg pair and its images move on 1/y² + 1/z² = constant (classical; checked).

**F2 (X, inviscid; mirror-symmetric vortex, plane walls, plane shear along x). The mean shear gives a vortex no net streamwise vorticity, at any amplitude.** Over the half z > 0, whole depth and length:

    d/dt  int(z>0) omega_x dV  =  - int(z=0) v dw/dz dx dy   (+ viscous loss at the wall and at z = 0)

Proof: write the vorticity equation as a divergence. Only omega_z u is left on the plane z = 0, where w = 0. Put omega_z = dv/dx - du/dy and use continuity; every term with U(y) integrates to zero.
Random fields (periodic in all directions, two mirror planes, no wall; the wall terms are by hand: v = 0 and u = 0 there): the rate is the same to ten digits for shear 0, 1 and 30; zero (1e-13) for motion uniform along x, as it must be.
*In shapes:* shear does stretch the legs, but the background lines which the loop has lifted lean back by exactly as much. What feeds a vortex is its own flow, drawn in below and thrown up.
**Consequence:** a picture of one hairpin on a *fixed* mean shear counts the stretching and forgets the lean-back.

**F3 (X). Pair averages can't see which vortex lives.** Take a disturbance u and its reverse -u. All pair averages are equal. The right side of F2 is equal too (it is quadratic), but the quantity it feeds changes sign. So **one of the two is fed and the other is drained at the same rate**, in the same shear. A hand example of what is lost: sign with shape.
Second example: a round vortex acts on itself with strength 0.0001 (grid error); a field with the same spectrum and scrambled phases with 0.63 of its rms scale.

## Core 1 (best): impulse climbs through loops of growing size
**Claim.** Every turbulent line of mean vorticity belongs to a loop. Loops grow by lifting themselves and by joining with others. Joining keeps **impulse** (circulation times area), which is mean momentum, and loses part of the lines, which fall back to the wall side.
The constant stress near a wall is a steady stream of impulse from small loops to large ones, as the energy stream is in a box. The velocity profile is the count of heads passed on the way out.

### Form 1a: one loop per size
Unknowns: U(y); for each size h the number per wall area and size N(h), circulation G(h), growth speed c(h) = dh/dt, and the outline: width b(y;h) and stream position X(y;h). **Height and one further variable.**

1. Mean (X): nu U' + T = u_tau² (1 - y/H) in a channel.
2. Velocity as a count of heads (X once A1 holds): U(y) = int N G [ b(0;h) - b(y;h) ] dh, b = 0 above the head.
3. Stress as a stream of impulse (X once A1, A2 hold, y well below H): T = c N G a(h), with a(h) = int_0^h b dy the area of the loop.
4. Shape (X for thin lines): the outline moves with the fluid: c dX/dh = U(X) + own field + wall image + field of the other loops, up to sliding along the line. The own field is the Biot-Savart integral times G.
   The other loops enter through U only: a spanwise and streamwise average (A3).
5. Core (X while the legs lie nearly along the flow): they lengthen as t, so their core grows as **sqrt(2 nu t)**, not to the fixed size of a steadily strained (Burgers) vortex. The core is thus no free number.
6. Joining (A2): impulse kept.
7. Loss by cancelling of the two legs: for two round cores side by side, G_half = G erf(b / (2 a)), a the core radius of item 5 in exp(-r²/a²); exact for spreading alone, an approximation once they move.

**What follows in a layer with no size of its own, without any number put in.**
Sizes: b = h B(y/h), G = g u_tau h, c constant. Let B0 = B(0) and A = int_0^1 B.
- Equal steps in size: item 3 gives N = n h^-3. **Each doubling of size turns eight loops into one,** with twice the circulation, twice the width and twice the spacing along the flow.
  Impulse: 8 x 1 = 1 x 2 x 4, kept. Lines of vorticity: 8 against 1 x 2 x 2 = 4, so **half fall back at each doubling**: the return which F1 demands. Self-energy (G² h, logs dropped): 8 against 8, so joining is neutral.
- Hence all of the work of the mean flow, u_tau³/kappa per e-fold of height, must go to small vortices on the way. The form carries no equation for those.
- Item 2 gives 1/kappa = n g B0; item 3 gives u_tau = c n g A. Together

      kappa = (c / u_tau) x (A / B0).

  **The number of loops and their strength both cancel.** The slope constant is the growth speed of a loop in friction units times how full its outline is. Checked by summing three made-up outlines (0.3566, 0.3269, 0.8007 against 0.3566, 0.3268, 0.8013; the inputs are random and mean nothing).
- It does **not** yet give kappa: c follows from g and the shape (item 4), and **g is not fixed**. Count: three numbers (g, n, kappa), two conditions (velocity, stress). M1.
  I tried three closings. Energy: joining is neutral, so no condition. F2: brings in one more unknown, the cancelling between neighbours. Shape: item 4 may exist only for certain g; I can't show it, nor that it has a solution. The stream offset of the head may be a second free number.

### Form 1b: signed loops that meet (built differently: a collision balance)
Unknown f(h, b, G), G of either sign: height and two variables.

    d(h' f)/dh + d(b' f)/db + d(G' f)/dG = Q[f, f]
    Q: loops with overlapping spans meet at the rate |U(h1) - U(h2)| x overlap; overlapping parts join, the rest stay as smaller loops.
    Kept at each meeting: sum of G b (lines) if nothing cancels; sum of G b h (impulse) always. Self-energy may not grow.

- The joined height then follows: h = (G1 b1 h1 + G2 b2 h2) / (G1 b1 + G2 b2). For opposite signs the denominator can vanish and h runs away: read as a closed ring that leaves upwards. **This hole is not repaired** (M).
- "Every overlap joins" is a C (strength 1). If only a share p joins, N scales as 1/p, and p stays in the answer unless the sameness of form 1a removes it. Not shown.
- Loops of equal height never meet in this law, only through their own fields. Known fault.
- Pays for itself only as a population equation. Everything in it is a count of real loops, so f >= 0 is kept by gain minus f times loss.

### Form 1c (tried, failed in my hands)
"A loop gathers the lines it lifts": dG/dt = G S L / (2 pi b), L the leg length. It needs no birth rate. **F2 breaks it:** lifted lines of a long loop lean back and feed nothing. Only the ends count, and how much is a pressure integral over the shape. Kept as a lesson.

### The usual demands, form 1a
| Demand | State |
|---|---|
| Energy | total lost = work of the mean flow by item 1. How it splits inside is not described |
| Possible averages | N >= 0 and real loops give possible stresses. Not a guarantee that a solution exists |
| Uniform carrying | only differences of U enter, and all lines ride together. A large slow swirl moves whole loops and changes nothing here |
| Turning | loops are built on the local direction of mean vorticity, no grid axis. Where the mean spirals with height, a loop spans two directions: not written |
| No-slip, y³ | **fails**: images give v = 0 but slip at the wall. The viscous layer needs its own solution. M2 |
| Laminar | N = 0 leaves nu U' = stress: exact. Whether loops die at low speed depends on M2; F2's feed goes as G², its loss as nu G, so there is a threshold in G/nu |
| Rotation (along the span) | lines of absolute vorticity, 2 Omega - U'. Same loops, other count. At zero absolute vorticity "+" and "-" lines are equal in number; their impulse streams must be summed with sign. Our second of ten ideas fell near here: a real risk |

**Flows in words.** *Box without mean flow:* no net lines, T = 0; says nothing on decay (no answer, not a pass). *Jet:* lines of opposite sign on the two sides; loops close across the axis and cancel there, impulse is the jet's momentum, so its flux is kept by construction; the spreading rate needs g again.
*Curved or turning channel:* loops with G b h replaced by the moment of momentum; one side lifts, the other presses down. *Unequal walls:* two families with their own u_tau; where they meet, lines cancel. The place is where the two streams of lines are equal, which is not where U' = 0. *Outer layer:* loss of loops by meeting the other wall's family is not written. M3.
**2-D and 3-D:** loops need the mean vorticity lines and, per line, a size. No wall distance, but a path to the surface the lines came from. Corners: parked.

### Cost (counted, not timed)
One outline: 200 points, 4e4 pairs x about 500 operations for the field and its derivatives, plus a 600-unknown solve (7e7): 1e8 per Newton step, 20 steps, 2 s. 60 sizes x 10 rounds with U: 1200 s, **0.3 core hours at Re_tau 180**. Sizes go as the logarithm of speed, so growth is close to p = 0; the line allows 30.
Form 1b with 40 x 20 x 20 states: 2.6e8 pairs per sweep, 100 operations, 100 sweeps: about 0.7 core hours. Both assume that the iteration converges.

## Core 2: momentum is carried by winding up the mean shear
**Claim.** A vortex carries momentum by winding the mean profile round itself, and stops when it is wound: motion first back and forth, then mixed. What pairs lose is that the *same* vortex does all of the winding.
- **Form 2a (X for one thin straight vortex along the flow).** Momentum carried at time t per length, inside a radius d, for G t much below d²:
  -int uv dA = S G² t / (8 pi) x [ ln(2 pi d² / (G t)) + 1 - 0.5772 ]. No viscosity in it. It depends on d only by a logarithm. (By hand: the wound shear is S r sin(theta - G t / 2 pi r²); the integral of sin(p)/p² gives the bracket.)
- **Form 2b.** T(y) = int K(y, y') U(y') dy', K the chance that fluid at y came from y'. For motion uniform along x, K is non-negative and its rows and columns sum to 1 (X), so the carriage can be against the local gradient without anything negative.
- **Missing:** lifetime and spacing d. For motion that varies along x, pressure breaks the rule in 2b. Wound shear alone can't feed the vortex (F2). Relatives: Pearson & Abernathy 1984, Moore 1985, Kawahara et al. 1997 (from memory).
- *Kills the claim:* swirls that carry most of the stress while turning less than a small part of one turn in their life. *Kills 2a:* the logarithm absent for a single exact vortex.

## Core 3: each vortex leaves exactly one like itself
**Claim.** In a steady flow the average number of offspring is one. This fixes the mean shear; the stress fixes how many vortices there are. No amplitude is left over.
- **Form 3a.** N(q) = int R(q | q'; U) N(q') dq', q = (height, G/nu, width). Largest eigenvalue of R[U] = 1 gives U; item 1 gives the size of N.
- **Form 3b.** One vortex in a cell made of its average neighbours that returns to itself, larger by a factor: a steady problem in co-growing coordinates. The factor is part of the solution.
- **Missing:** R, a whole function. It needs one table made once from the exact equations for a single vortex in shear. That is a simulation, so the owner's yes. "Offspring" needs a definition without a threshold; I have none.
- *Kills the claim:* a steady flow whose vortices come mostly from outside forcing. *Kills 3a:* R depending on how many neighbours there are; the next paragraph says that it does.

## What can't be done, under stated conditions
**One vortex, solved once and alone, never becomes exact in a wall layer, however high the speed** (order-of-size argument, not a proof). Conditions: constant stress, sizes proportional to y, stress carried by vortices of circulation G at n per area, life T of at least about 1/S (shear needs that long to tilt).
1. From 2a, stress is about n G² S T/(8 pi), so with S T near 1, n G² is about 8 pi u_tau² / logarithm.
2. Neighbours are negligible only if n G T is small, that is if G is far above 8 pi u_tau²/S.
3. A pair of width b rises G T/(2 pi b) in its life, at most about y. With b at most about y and S = u_tau/(kappa y), this caps G at about 2 pi u_tau y/kappa.
4. So n G T is at least about 4 kappa² / logarithm: **a fixed number, the same at every speed.** Raising the speed never makes it small. Whether the number itself is small enough can't be said without g and kappa. *It fails if* carriers are much wider than their height, or live much shorter than 1/S.
Any life story must therefore contain its neighbours (1a does it through U only, its main weakness).

## Lists
**Assumptions (form 1a), 3:** A1 all turbulent mean vorticity sits in thin loops. A2 joining keeps impulse, and the loops lost on the way keep none. A3 neighbours act through the mean only, besides joining.
**Choices, 2:** all loops of one size are alike; "+" loops only. (Kumar et al., read after F1 was written and in summary only, credit hairpins with about half of the vorticity stream and vortices around downdrafts with the other half: F1 says both signs count, so the second choice is probably wrong.)
**Missing, 3:** M1 loop strength g. M2 the viscous layer, hence the level of the profile. M3 loss of loops in the outer layer.
**Numbers used:** 2 pi, 8 pi, 1/2 (Biot-Savart), 2 nu t (leg stretching), 0.5772 (integral). None from an experiment or a simulation.

**Expected, in words.** I expect c to come out below u_tau. I can't say more on the slope without g and won't guess it. No box or weak-shear number: no answer.
**Surprising prediction.** Heads of loops grow away from the wall at kappa u_tau x B0/A: **at least kappa u_tau if loops narrow upwards, tied to the slope, the same at every size and speed**; and per wall area their number falls eightfold per doubling of size. A second one, from F2: cut any flow at the mirror plane of an updraft; the stretching of the legs by the mean shear and the lean-back of the lifted lines cancel.
**Kills the claim:** impulse that does not pass from size to size, for example large loops fed straight from the wall, or stress in the log layer carried mostly by vortices which never join. **Kills form 1a:** no outline solves item 4 for any g; or one for every g.
**Weakest point:** g is missing, so today the form relates kappa to a speed and predicts neither.

## Before us
- Loops of growing size on a wall: Townsend; Perry & Chong 1982; Perry, Henbest & Chong 1986; Woodcock & Marusic 2015; Marusic & Monty 2019 (from memory; listed in our `prior_art_reports/I23_eddy_superposition.md`). They set the number per size and the strength from the log law. I derive eight-to-one from kept impulse, and the strength cancels in kappa. *The h^-3 count itself is theirs.*
- Mean flow as a stream of vorticity: Taylor 1932, Huggins 1994, [Eyink 2008](https://arxiv.org/abs/0809.1165), [Kumar et al., plane Poiseuille](https://arxiv.org/abs/2302.03738), [Lighthill's mechanism in the log layer](https://arxiv.org/abs/2509.07746) (abstract only).
- Hairpins built up in a hierarchy: [Shen et al.](https://arxiv.org/abs/2504.06761) (search summary; densities prescribed). Joining of vortices as a statistical law: Takaki & Kovasznay 1978 (mixing layer; citation only). [Vortex-gas mixing layer](https://arxiv.org/abs/1212.6586): its authors warn that kinetic theories without correlations don't apply there. That warning hits 1b.
- Three web searches found no collision balance of wall loops with impulse kept, and no statement of F2. That is not a full prior-art check. The average of F2 over x is well known: rolls are fed only by motion that varies along x.
- **Ours:** searched "hairpin, attached edd, vortex, vorticity, loop" in ledger, backlog, ten ideas, round 3 and 4. Hits: ten ideas 1 (circulation mixed), 2 (impulse of one eddy: linear growth in fixed shear; here impulse is passed on by joining instead), 6 (filaments without direction of jets; my loops carry jets between the legs). Tancred TC: moving swirls, fell on the wall and on birth and death; M2 here is the same hole.

## Failed tries, a line each
- Loops attached to the wall that only rise: can't be steady (F1). Loops with the core of a strained vortex: shear stretches only as t, so the core never settles.
- Viscous death of legs as the clock: takes b²/(8 nu), far too long away from the wall. Death must come from neighbours.
- "Mean vorticity hops up and down without bias, so momentum is kept": true level by level only for motion uniform along x; otherwise pressure trades momentum and only the sum over the depth holds.
- Compact eddy with closed impulse law: dead already in ten ideas 2; not reopened.
**Not checked:** existence of an outline, any solve, A2 in any flow, viscous part of F2 by number, the papers marked from memory.
