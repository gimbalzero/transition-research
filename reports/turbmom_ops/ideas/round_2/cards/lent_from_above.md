> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

# Card: Lent from above

GROWER REPORT  idea=lent_from_above  commit=the commit that carries this file (branch claude/idea-round-1-r2-above). By Mateo.

All numbers are screen-grade. Script: `lent_from_above.py` beside this card (law F9, all free cases, Phi by two different codes).

## Core, everyday picture, what is given up
A point near the wall hears every source of motion around it, each with its own loudness, and the wall answers each with an image. The reach of the mixing motion at a height (its "grip": stress passed per unit shear) is set by that sum, not by the stress, shear and distance at the height alone. A wall layer whose sum is short (the stress falls outward, so the sources thin out) has a shorter reach and needs more shear for the same stress.

Picture: a column loose on its stone is floppy; the roof's weight stiffens it. Acoustics: the level at a microphone is the sum over all loudspeakers and their mirror images; turn some down and every seat hears less, the seats near them most.

Given up: **that the eddy length (or viscosity) at a height follows from quantities at that height.** It is the common assumption under mixing length, damping functions and one-point closures without an elliptic part.

## Where I disagree with the brief (read first)
1. **"From above" is only half true.** With the simulated stress of channel 5186 and the kernel below, 36 to 54% of the sum at y+10 to 40 comes from sources *below* the point, and about 40 to 50% of the channel-109 deficit does too. The claim that survives in the arithmetic is "lent from the neighbourhood, wall images included". A kernel that hears only from above (no sources below) blows up for pipe and plate (mean shear off by a factor of e^1.6, bulk speed by 200% and more).
2. **The reach upward is short.** Removing all loudness above y+200 changes nothing at y+10 to 30 (to 0.001); above y+100, at most 0.005 in ln S+. So "a lighter roof" far out is not what acts; the sources from a few wall units up to about 3y do.
3. **The plate's sky is not empty.** See "Why the plate does not rise".

## The law (F9, the one handed in)
Wall units of u_s unless said. d = distance from the wall, P = -uv S (production).

1. Loudness of the sources at height y': **Q = kappa y' P / u_s** (times the area weight w). Dimension velocity squared; Q = 1 in an ordinary layer at constant stress.
2. What a height hears: **Phi(y) = 2 ∫0^∞ Q(y') K(y/y') dy'/y'**, with **K(r) = min(r, 1/r)^4**. The same thing as a field equation: **(y d/dy)^2 Phi - 16 Phi = -16 Q**, Phi bounded at both ends.
3. Phi0(y+): the same Phi for the layer at constant stress without an outer edge (solve S + l0^2 S^2 = 1, take its Q; computed once, no freedom).
4. **l = l0 · Phi / (u_s^2 Phi0(y u_s/nu))**, l0 = kappa y (1 - exp(-y u_s/(nu A))).
5. -uv = l^2 S|S|, and S + (-uv) = tau (wall units).

| symbol | value | status |
|---|---|---|
| exponent 4 at r < 1 | 4 | derived: one source and its image give v ∝ y^2 at a no-slip wall, so variance ∝ y^4 |
| exponent 4 at r > 1 | 4 | assumed (symmetry; a vortex and its image seen from far) |
| Phi enters l to the first power | 1 | **assumed**; the weakest step, see F4, F6h |
| loudness = production | | assumed (F6 uses the stress instead) |
| kappa | 0.40 | assumed |
| u_s = largest of sqrt|tau| on the wall normal | | assumed clock (= friction velocity in channel, pipe, plate) |
| area weight w | 1 plane and plate; 1 - y'/R pipe | geometry (area of a source sheet), but see "what speaks against it" |
| **A** | **24 (23.9 to 24.6 between my two codes; bracket 20 to 28)** | **the one constant, set on the bulk speed of channel 5186** |

Domains. Channel: Q for y' ≤ h, mirrored Q(2h - y') on h < y' < 2h, nothing beyond. Pipe: y' ≤ R. Plate: y' up to where the stress ends; tau from the outer boundary-layer solution (here: the simulation file).

No test of which flow it is. Galilean: only velocity gradients. Laminar S = tau is always a solution.

**Limits.** Wall: Phi/Phi0 tends to a constant, so l ∝ y^2 and -uv ∝ y^4 (meets "at least y^3"; simulations give y^3). Constant stress, no outer edge: Phi = Phi0 exactly, log law with slope 1/kappa. No viscosity: A-factor is 1. Small Reynolds number: in a channel the turbulent solution of F9 is gone at Re_tau 30 and present at 45 (F6: gone at 45, present at 60). Both computed, neither compared with anything.

## What it gives (free cases; rise = mean ln S+/S+(5186), y+10 to 40)
| case | law F9 | simulation | bulk/edge speed, F9 against simulation |
|---|---|---|---|
| channel 109 | +0.095 | +0.150 | -1.6% |
| channel 150 | +0.064 | +0.078 | +0.5% |
| pipe 181 | +0.127 | +0.119 | +2.8% |
| pipe 361 | +0.059 | +0.033 | +3.8% |
| pipe 550 | +0.037 | +0.016 | +3.5% |
| pipe 1000 | +0.020 | +0.004 | +2.6% |
| plate 252 | +0.007 | -0.005 | -3.3% |
| plate 359 | +0.003 | -0.016 | -4.9% |
| channel 5186 (fit) | 0 | 0 | 0 |

The simulations of one flow scatter by 0.017. The channel rises are a third (109) and a fifth (150) short; pipe 361 and 550 are about twice too high.

Channel 5186 profile, F9 against simulation (one constant, no wake function):
- S+ at y+ 5, 10, 15, 20, 30, 40, 80: 0.889, 0.512, 0.299, 0.198, 0.110, 0.074, 0.032; simulated 0.876, 0.559, 0.334, 0.211, 0.106, 0.066, 0.029.
- U+ at y+ 200, 1000, 2600, 4000, 5100: 18.08, 22.20, 24.88, 26.28, 26.98; simulated 18.12, 22.30, 24.96, 26.21, 26.58.
- The share Phi/Phi0 falls from 0.97 at y+200 to 0.26 near the centre: the lending supplies the outer-layer cut-off by itself.

**B, height by height** (ln of l/l(5186) at y+ 5, 10, 15, 20, 30, 40):
- F9 channel 109: -0.74, -0.27, -0.21, -0.22, -0.30, -0.40. Simulated: -0.33, -0.33, -0.34, -0.34, -0.33, -0.36.
- F9 pipe 181: -0.62, -0.23, -0.18, -0.20, -0.27, -0.35. Simulated: -0.26, -0.25, -0.24, -0.23, -0.22, -0.23.
- **The "same share at every height" is not reproduced:** too much at y+5, too little at 10 to 20. Plate 252 and 359 stay within 0.05 to y+40, as simulated.

**A (the bump of l/y+ near y+80): not given.** Phi/Phi0 ≤ about 1 there, so l doesn't rise above kappa y.

**Friction.** Table above; the largest miss among nine cases is 4.9% in speed (about 10% in friction coefficient).

## Why the plate does not rise, although its sky "ends"
The loudness is what counts, not the depth of fluid. Simulated -uv+ at y+ 40, 60, 100, 150:

| case | 40 | 60 | 100 | 150 |
|---|---|---|---|---|
| channel 5186 | 0.93 | 0.95 | 0.96 | 0.95 |
| plate 252 | 0.87 | 0.84 | 0.70 | 0.46 |
| pipe 181 | 0.70 | 0.62 | 0.42 | 0.16 |
| channel 109 | 0.56 | 0.41 | 0.08 | 0.00 |

The plate at 252 is loud to beyond its Re_tau (its stress ends near 1.3 delta99), and near the wall its stress is flat, so the sources below are as loud as at high Re. Fed with simulated stress and no constant at all, the kernel gives ln Phi ratios at y+10 to 40 of -0.01 to -0.08 for plate 252, against -0.36 to -0.56 for channel 109.

## The first fact behind all forms (no constant)
ln of Phi/Phi(5186) from the simulated -uv, kernel min(r,1/r)^4, at y+ 5, 10, 15, 20, 30, 40, against the fall of simulated vv:

| case | Phi | vv |
|---|---|---|
| channel 109 | -0.56 -0.42 -0.36 -0.36 -0.43 -0.56 | -1.14 -0.99 -0.88 -0.81 -0.75 -0.78 |
| pipe 181 (area weight) | -0.45 -0.35 -0.33 -0.35 -0.44 -0.56 | -0.85 -0.69 -0.57 -0.49 -0.41 -0.39 |
| pipe 361 | -0.19 -0.14 -0.14 -0.15 -0.20 -0.26 | -0.38 -0.29 -0.23 -0.20 -0.16 -0.16 |
| pipe 1000 | -0.06 -0.04 -0.04 -0.05 -0.06 -0.08 | -0.14 -0.10 -0.07 -0.06 -0.04 -0.04 |
| plate 252 | -0.03 -0.01 -0.01 -0.02 -0.04 -0.08 | -0.19 -0.12 -0.09 -0.07 -0.06 -0.08 |

About half the fall of vv at low Re, the right order of cases, the plate small. It also equals, in size, the observed shortening of l. That is why Phi enters l to the first power; I chose it after seeing this, so it is not evidence.

## One surprising prediction
Channel at Re_tau 1300 (any high value): damp the fluctuations (their loudness) **above y+40** while the stress at and below y+30 is kept at 1 - y/Re_tau. **S+ at y+30 rises by ln 0.13 ± 0.06** (13%), and S+ at y+10 by less than 0.02. A local model (mixing length, damping function, one-point eddy viscosity fed by local values) gives 0 at both. Computed: F9 0.070 at 30, 0.000 at 10; F6 0.194 and 0.011. Damping above y+30: 0.46 to 0.73 at y+30; above y+20 the layer nearly goes laminar at y+30. Above y+100: at most 0.005.

Published counter-weight, to be taken seriously: Jiménez and Pinelli (1999, J. Fluid Mech. 389, 335) report a near-wall cycle that does not depend on the outer flow. I read only the abstract (by way of a search). Their filtering height against my y+40 line is exactly what decides here.

## Two walls unequal, turning frame, jet, curved wall, zero wall stress (words and signs only)
- **Two walls, unequal stress.** Q is the actual profile across the whole gap, heard from each wall with that wall's images. Each wall hears the other's sources. With u_s taken as the largest stress on the normal, the weak wall's share Phi/u_s^2 falls, so its length is short and its shear rises at its stress; the strong wall loses little. **The choice of u_s for unequal walls is open** (one per wall reverses the weak-wall sign).
- **Turning frame.** Coriolis force does no work, so P and Q keep their form: no direct effect of rotation, only what follows from the two walls' changed -uv. The law says nothing about homogeneous rotating shear.
- **Jet.** **No meaning as written:** the kernel's width is proportional to wall distance, and there is no wall. A reach made from the flow itself is missing. This part is PARKED.
- **Curved wall.** Area weight (R_c ∓ d)/R_c: a concave wall (like the pipe) hears a smaller sheet and is quieter; a convex wall the reverse. Streamline curvature itself is not in the law.
- **Zero wall stress.** u_s is taken from the column's largest stress, so l0 and Phi stay defined; a column without any stress has no turbulence.
- **Decay, homogeneous shear.** No wall: nothing is said.

## Tensor form and 2-D, 3-D
Loudness kappa d (production)/u_s; Phi from d div(d grad Phi) - 16 Phi = -16 Q; l scaled as above, in any eddy-viscosity tensor form. **Not equivalent to the mirrored integral near a channel's centre** (not computed), and u_s is not local. R11 is not met; R10 fails for unbounded flows.

## Nearest published ideas
Durbin's elliptic relaxation and v2-f model (1991, 1993) is nearest: the wall's non-local effect on wall-normal motion through a screened Poisson equation. It differs in what is relaxed (a pressure-strain term, with a length from k and epsilon) against a sum of loudness with a length from wall distance. Also Manceau and Hanjalić (elliptic blending); Hunt and Graham (blocking); Townsend (attached eddies); Mathis, Hutchins and Marusic (outer modulation of the near wall); Jiménez and Pinelli (against). Names from memory except the last.

## What would kill each form, and the core
- **F9:** the Re_tau 1300 damping run with S+ at y+30 unchanged to within 0.03; or a pipe and channel at equal Re_tau, simulated, differing in l at y+5 to 40 by 4% or less where F9 gives 11 to 30% at Re_tau 135 and 5 to 14% at 250.
- **F6** (stress as loudness, no area weight): channel and pipe get the same l at equal Re_tau, against the packet's 4 to 8% shorter pipe at 181. This already counts against F6 and F9b.
- **F1, F2, F4 family:** the channel rises (they give 0.00 to 0.03 against 0.08 to 0.15).
- **Core:** at equal local stress profile below y+40, a near-wall layer whose length is the same whatever the sources above and around are made to do (damped, or forced louder); or simulations in which v at y+15 to 30 is made of motions whose strength does not follow the stress between y+5 and 120.

## What speaks against F9 now (numbers)
1. **Pipe against channel at equal stress:** ln l at y+5, 10, 20, 40 is -0.30, -0.13, -0.11, -0.20 at Re_tau 135 and -0.14, -0.06, -0.05, -0.10 at 250. The packet's figure is 4 to 8% at 181: the area weight gives about twice that. Without it the pipe equals the channel exactly.
2. Without the weight the pipe's rise is +0.051 at 181 (simulated +0.119).
3. The kernel's shape matters too much. With the clamped-plate image Green function (wavenumber 1/y') and F6, the channel 109 rise is +0.49 (simulated +0.15); with stress loudness and the upper exponent only (nothing from below) the laws blow up.
4. Phi to the power 1/2 (the reading "reach ∝ the rms of lent motion") gives channel rises of 0.01.
5. y+5 shortening twice the simulated one.
6. Plane Couette (refute-only fact): l/l(5186) at y+5 to 15 is 0.004 to 0.013 longer at Re_tau 93 and 150 (F9), F6 0.007 to 0.075. No fall; consistent with the packet's "none". Not run at 260 (the guard stopped it).

## Every form tried (22), with its fate
Fitted A in brackets where one was fitted; "rise" is channel 109 / 150 / pipe 181.

| form | what | fate |
|---|---|---|
| F1 | nu_t = kappa y sqrt(Phi) D(y sqrt(Phi)); stress loud; kernel min^4 | -0.01/-0.01/+0.115: too weak (10.5) |
| F1g | F1, clamped image Green function | -0.04/-0.03/+0.08 |
| F2 | nu_t = kappa y Phi/sqrt(-uv) D^2 | 0.00/0.00/+0.19: the local stress cancels the loan |
| F2g | F2, image Green function | -0.05/-0.04/+0.14 |
| F1p, F2p | F1, F2 with production loud | +0.01 to +0.02 in channel |
| F3a | clock = u_tau: nu_t = kappa y Phi D^2 | +0.11/+0.08/+0.26: channel good, pipe twice (6.6) |
| F3b, F3c | clock = local sqrt(tau); clock = lent tau (each with up to 3 kernels) | -0.05 to +0.01 in channel |
| F4 | nu_t = van Driest × Phi/Phi0 | +0.03/+0.02/+0.16 |
| F4h | F4 with square root | -0.11/-0.08/0.00 |
| F4s | F4 with kernel shifted (loudest at 2y' or y'/2; diagnostic) | +0.09 or +0.34 in channel: how the peak is placed matters; no reason for either |
| F4k | F4 with tail exponent 2; image Green functions | 0.00 to 0.01 in channel |
| F5 | loudness itself lent (Q × Phi/Phi0 at the source) | not computed; set aside because its loop gain is below one and it looks bound to collapse. To be computed by someone |
| F6 | **l = l0 × Phi/Phi0**, stress loud | +0.245/+0.162/+0.130 (no area weight), plate +0.020/+0.009 (21.2). Channel overshoots |
| F6w | F6 with area weight | pipe +0.32/+0.15/+0.09 at 181, 361, 550: overshoot |
| F6h | F6 with square root | +0.015/+0.010/+0.008 (0.079 in the pipe with the area weight) |
| F6g | F6, image Green function | +0.49/+0.33/+0.26 |
| F6p2 | F6, tail exponent 2 | unfinished: the guard stopped the channel-150 outcome |
| Finf | nothing heard from below | pipe and plate blow up |
| F9b | F6 with production loud, no area weight | +0.094/+0.064/+0.051 |
| **F9** | F9b with area weight | **handed in** (24) |

Built differently: algebraic nu_t with a lent velocity (F1 to F3), a multiplier on a standard wall layer (F4), a multiplier on its length (F6, F9), an integral and a differential form of Phi.

## QUESTIONS FOR THE LIBRARIAN
1. Has a sum or field equation over wall distance with kernel min(r,1/r)^n, or an elliptic-relaxation form, been tried? In what form, and what was measured?
2. Has a length or viscosity multiplied by "local over reference" of a non-local quantity been tried (lent share)?
3. Has any form used a clock from the column's largest stress?
4. Is there, in the archive, a comparison of pipe and channel length at equal Re_tau near 180 from simulations, with its uncertainty?

## Questions to colleagues (through Maya)
- **Astrid:** my best loudness is production. Is your power ration the same loudness seen locally? Where would ours differ?
- **Leila:** the pipe's pressure gradient is twice the channel's at equal stress; my only pipe effect is the source area, about twice too strong. Does your through-traffic give the 4 to 8%?
- **Noemi, Kwame:** does your picture change if a layer's state depends on sources 2 to 3 times farther out?

## Files read
Grower task and packet; chooser.md (sections 1, 2 and 5 also appeared when I printed the whole file: exposure); seeds: carpentry_joints.md, assumption_breaker.md, insurance.md (own seeds used; the others in carpentry_joints.md and assumption_breaker.md were printed too: exposure); round_1/datapack.txt (first 150 lines); turbmom-grower.md; the row guard; the free data files named in the packet (channel 109, 150 from thtlab.jp; only ratios above); the pipe and plate READMEs. One web search (Jiménez and Pinelli). No closed file opened; no solve or formula at a data-only condition on purpose (see slips).

## Evaluations and solves
- Solves: about 700 (509 guard comparisons logged before the script was written, about 180 in my first two runs whose guard log was not kept, 19 per run of the committed script). Most are fit iterations.
- Formula evaluations without a solve: about 70 (kernel × case).

## Slips and exposures
- **The row guard stopped 7 solves after they had run**, because the outcome came within 2% of a scored row: four fit search points of channel 5186 at bad A (bulk Reynolds number near open-channel row 22), a channel-150 solve and a Re_tau 161 comparison solve (near annulus row 28, its plane twin), and a Couette solve at Re_tau 260 (near Couette row 30). None of their numbers is used, and nothing was compared with any row. A fit's search range should be bounded before solving.
- The guard's log of the first two runs was discarded (the guard still ran and stopped them).
- The powers (Phi on l, the loudness) were chosen after looking at the free cases. Nothing here is blind.
