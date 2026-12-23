> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

# Card, second version: Lent from above

GROWER REPORT  idea=lent_from_above  commit=the commit that carries this file (branch claude/idea-round-1-r2-above). By Mateo, for Maya's second round.

Screen-grade, nothing blind. Script: `lent_from_above_v2.py` (all channel and pipe profiles through `starter.py`). The first card stays; this one says what changed.

## What the second round found, in five lines
1. **My first card's pipe agreement was not earned.** It came from an area weight (1 - y'/R) that no image calculation gives. Done properly, a pipe is heard like a flat wall, or slightly louder.
2. **No reason from sound for the power I used.** Incoherent sources give an intensity; on the viscosity that gives nearly no channel rise (+0.010 at 109).
3. **Evenness can't come out of the field equation.** It needs either sources silent below y+40 or one factor for the whole layer. Both are brought in from outside.
4. **The control says the channel effect is the idea's:** without the lent share the same law gives *negative* rises (-0.125 at 109).
5. **Borrowed:** from Astrid, one factor paid over the band y+ 10 to 40.

## Added after Bea's answers: F16, and it is now the law handed in
Bea's archive has a screened Poisson equation for a velocity scale (on paper there, source |stress|, width in wall units). I ran that shape with my loudness: **Phi - L^2 Phi'' = kappa d P / u_s**, L fixed in wall units, no flux at the wall (a hard wall's mirror), share Phi/Phi0, l = l0 Phi/Phi0. It borrows the fixed width from that relative and drops my width proportional to height.

| L (A) | channel 109 / 150 | pipe 181 / 361 / 550 / 1000 | plate 252 / 359 | speed error, all free cases |
|---|---|---|---|---|
| **25 (23.9)** | +0.159 / +0.105 | +0.083 / +0.037 / +0.022 / +0.010 | +0.022 / +0.010 | -5.0 to +1.2% |
| 15 (23.9) | +0.117 / +0.078 | +0.062 / +0.028 / +0.017 / +0.008 | +0.013 / +0.006 | -5.1 to -0.1% |
| 40 (23.9) | +0.221 / +0.153 | +0.123 / +0.053 / +0.032 / +0.015 | +0.041 / +0.019 | -4.7 to +3.5% |
| simulated | +0.150 / +0.078 | +0.119 / +0.033 / +0.016 / +0.004 | -0.005 / -0.016 | |

-ln(l/l_5186) at y+ 5, 7, 10, 15, 20, 30, 40, L = 25: channel 109 0.32 0.31 0.31 0.31 0.32 0.37 0.44 (simulated 0.34 0.33 0.33 0.34 0.34 0.33 0.36); pipe 181 0.18 0.17 0.17 0.17 0.17 0.19 0.23 (simulated 0.26 0.25 0.25 0.25 0.24 0.22 0.23).

- **Evenness without imposing it:** sources a distance below L are all heard alike, so the share is nearly flat there. This answers question 2 in part: the common place is a **width fixed in wall units**, not a loud height.
- **Price:** L = 25 is a second number, **chosen after sight** (15 to 40 moves the channel rise from 0.12 to 0.22). Nothing in sound or images gives it; near the wall a viscous length is the only one there is. A = 23.9 is the one fitted constant; kappa, the power 1 and production as loudness are as before.
- **It moves away from the seed:** the reach no longer grows with height, and with no wall stress L in wall units has to come from the column's largest stress. The pipe is still heard as a flat wall (no ring term computed here), so it is still short at 181, and the plate rises by 0.02 where nothing happens.
- F15 stays as the form with no fixed width. E1 to E3 were not run on F16.

## The law handed in before Bea's answers (F15, "tensb")
Wall units of u_s. d = distance from the wall, P = -uv S.

1. Loudness Q = kappa d P / u_s (no area weight).
2. Field equation, any duct: **d div(d grad Phi) - 16 Phi = -16 Q**, div as the geometry writes it. Flat wall: (y d/dy)^2 Phi - 16 Phi = -16 Q, the same as the sum 2∫Q min(r,1/r)^4 dln y' over heard heights r = y/y' (channel: the other half mirrored). Pipe: (1/r) d/dz(r dPhi/dz) - 16 Phi = -16 Q, z = ln d, no flux at the axis.
3. Phi0: the same Phi for the flat layer at constant stress without edge.
4. **lambda = ∫Phi dln y over y u_s/nu = 10 to 40, divided by ∫u_s^2 Phi0 dln y over the same band** (from Astrid: one number, paid over a band).
5. l = lambda kappa d (1 - exp(-d u_s/(nu A))); -uv = l^2 S|S|; S + (-uv) = tau.

**Numbers, counted honestly.**

| number | status |
|---|---|
| **A = 29.3** (search kept inside 18 to 30) | the one constant, on the bulk speed of channel 5186 |
| kappa 0.40 | assumed |
| exponent 4 below the source | derived (no-slip image) |
| exponent 4 above the source | assumed |
| power 1 of lambda on the length | **chosen after sight** |
| loudness = production (against stress) | **chosen after sight** |
| band 10 to 40 | **two numbers, chosen after sight** (they are the range of the facts) |
| u_s = largest sqrt|tau| on the normal | assumed |

## Friction and rise (free cases; A fitted per form on 5186 only)
"Minus idea" = the same law with lambda = 1 (van Driest at A = 29.3, no outer cap).

| case | simulation rise | F15 rise / speed error | minus idea rise / speed | starter control() rise |
|---|---|---|---|---|
| channel 109 | +0.150 | +0.099 / +1.0% | -0.125 / -10.4% | -0.102 |
| channel 150 | +0.078 | +0.068 / +2.5% | -0.087 / -6.2% | -0.079 |
| pipe 181 | +0.119 | +0.054 / -0.6% | -0.070 / -7.2% | -0.066 |
| pipe 361 | +0.033 | +0.025 / +1.4% | -0.033 / -2.3% | -0.032 |
| pipe 550 | +0.016 | +0.016 / +1.4% | -0.020 / -1.2% | -0.020 |
| pipe 1000 | +0.004 | +0.008 / +0.8% | -0.010 / -0.7% | -0.010 |
| plate 252 | -0.005 | +0.010 / -7.0% | -0.010 / -8.5% | not run |
| plate 359 | -0.016 | +0.005 / -8.2% | -0.004 / -9.0% | not run |

Maya's Cess figures (+0.124 at channel 109, +0.082 at pipe 181, +0.135 on the plate) are for a different control; I did not rerun them.

Channel 5186: S+ at y+ 5, 10, 20, 40, 80 is 0.917, 0.569, 0.223, 0.081, 0.033 (simulated 0.876, 0.559, 0.211, 0.066, 0.029). **The plate's friction is worse than in the first card** (-7 and -8% against -4 and -6%): one factor for the whole layer throws away the outer cut-off that the height-by-height share supplied.

## Answers

### 1. What is lent: amplitude, intensity, reach?
- **Intensity.** Independent sources add in mean square, so Phi is a variance of the motion. Intensity times a clock the stress does not touch gives a viscosity: nu_t ∝ Phi. That is the one reading I can defend, and in the law (F4, "int") it gives channel rises of +0.010 and +0.006.
- **Amplitude.** If the sources move together, amplitudes add: Phi_a = ∫min(r,1/r)^2 sqrt(Q) ("amp"), length ∝ Phi_a. Rise +0.032 and +0.022, pipe +0.120.
- **Reach.** The image argument sets the shape of the kernel, not a length that shrinks.

So **the first power of Phi on the length (nu_t ∝ Phi^2 at given shear) has no acoustic or image argument.** It is chosen because its size fits.

The one way I found to the channel rise with the defensible power is Noemi's smallest lot: silence every source below y+ 40 and put the share on the viscosity ("intlot"): +0.212, +0.139, pipe +0.224 (all too much). With the lot at 25 it is +0.065, +0.043; at 60, +0.50, +0.31. A dial, not an explanation.

### 2 and 3. Where the number comes from, and evenness
Exact: if no source is loud below y1, then Phi = C y^4 for all y < y1, and every height below loses the same share. So evenness needs a quiet floor, and **the loudest source of my core, production, peaks near y+ 12**, inside the range that must be quiet. The field equation can't make the place. Silencing by hand (H = 40, "lot") gives exact evenness and twice the rise.

The wall coefficient alone (share = lim Phi/y^4, no chosen height) collapses to laminar: it is ruled by the sources near y+ 10, which feed on themselves.

-ln(l/l_5186) by height (y+ 5, 10, 20, 30, 40):

| case | simulated | F9 (first card) | F15 |
|---|---|---|---|
| channel 109 | 0.34 0.33 0.34 0.33 0.36 | 0.74 0.27 0.22 0.30 0.40 | 0.28 at all |
| channel 150 | 0.22 0.20 0.20 0.19 0.22 | 0.50 0.18 0.15 0.20 0.26 | 0.19 at all |
| pipe 181 | 0.26 0.25 0.24 0.22 0.23 | 0.62 0.23 0.20 0.27 0.35 | 0.15 at all |
| plate 252 | 0.04 0.00 -0.01 -0.00 0.06 | 0.01 0.00 0.01 0.03 0.05 | 0.02 at all |

F15 is even **because I imposed one factor**. My number at 40: the band's two ends, not derived. What would have to be known: why the layer below about y+ 40 moves as one (a mode that can only be excited as a whole).

The rise in S+ is not even, and needs no help: F15 channel 109 gives ln S ratios -0.01, 0.08, 0.12, 0.09, 0.03 at y+ 5, 10, 20, 30, 40 (simulated 0.01, 0.11, 0.17, 0.14, 0.11).

### 3 (yours) and 4. Pipe against channel, plate
**The image problem in a circle.** A ring of independent streamwise line vortices at distance y' from the wall of a circle, potential zero on the wall (Green function ln of distances to vortex and image), cores smeared over 0.2 to 1.0 y'; intensity of v at y, divided by the same for a plane sheet (R+ = 181):

| y' | area weight | y = 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| 5 | 0.97 | 1.04 | 1.04 | 1.08 | 1.16 |
| 20 | 0.89 | 0.86 | 0.94 | 1.16 | 1.20 |
| 40 | 0.78 | 0.66 | 0.72 | 0.86 | 1.37 |
| 80 | 0.56 | 0.33 | 0.36 | 0.43 | 0.63 |

(ratio 1.000 at R = 1e5, as it must.) A concave wall **focuses the near sources** and dims the far ones. The near ones carry the sum, so:

| pipe rise at | 181 | 361 | 550 | 1000 |
|---|---|---|---|---|
| simulated | +0.119 | +0.033 | +0.016 | +0.004 |
| area weight (first card) | +0.126 | +0.059 | +0.037 | +0.019 |
| image in a circle | -0.001 | -0.001 | -0.001 | -0.002 |
| field equation with ring term | +0.051 | +0.023 | +0.015 | +0.007 |

The field equation's ring term does nothing (it equals the flat-wall result to the third digit). **No geometry calculation of mine gives the pipe's 4 to 8%**; the image problem goes the other way or cancels. What part of F15 gives the pipe its rise: only its Re_tau, as for a channel. So the pipe at 181 gets about half the simulated rise. Limits of the calculation: line vortices along the stream, inviscid wall; azimuthal (ring) vortices not done. Bea's ring term in a stress transport equation does shorten; a screened potential does not.

**Plate:** nothing, because its stress near the wall is flat and it is loud to beyond its Re_tau (first card). +0.010 and +0.005 against -0.005 and -0.016.

### 4 (yours). The kernel's width without a wall
The width comes from the distance to the image, and from attached sources whose size is their height. With no wall there is neither. **Nothing in the card makes a width there; PARKED.** A width from the source's own field (stress over its gradient, or S over dS/dy) would be a different, second kernel; I have no derivation that joins them.

### 5 (yours). Astrid's balance and my sum
Both are production. Mine is Phi(y) = 2∫P kappa y' K(y/y') dln y'. With a box for K over a band, that is her band budget (production weighted by height over ln y); with K peaked, mine is a local average of hers at every height. They differ in what is paid: she solves for the factor that makes the band's production meet a ration; I compute the factor from the sum and let production fall where it falls. F15 is the two joined, and it behaves like F9 in the channel.

### 6. Zero wall stress, thin cylinder, rising stress (words and signs)
- **Zero wall stress:** u_s is the column's largest stress, so A-factor and Phi stay defined; the share is set by the sources above.
- **Thin cylinder:** stress falls fast by spreading, so sources fall: length **shorter** than at high Re, the sign of the packet's fact. A convex wall's image problem is not computed; the ring term of the field equation lowers the reach outward. Nothing was set on it.
- **Stress rising outward:** louder sources above, share above 1, length **longer**: the sign of Bea's fact (I read it, so this is not a prediction).

### 1 (all). The thought experiments
Mean ln(S/S of the same law in channel 5186), y+ 10 to 40; E3 against the law in the channel at 1400 without the dip.

| law | E1 | E2 | E3 at y+15 | E3 at y+25 |
|---|---|---|---|---|
| **F15** | -0.000 | +0.180 | +0.013 | +0.015 |
| F9 | -0.001 | +0.178 | +0.000 | +0.007 |
| minus idea | +0.002 | -0.217 | 0.000 | 0.000 |

Reading: a force that reaches beyond h/2 only is not heard near the wall (E1). Force only within h/2 (E2) raises the shear by ln 0.18 where a law without the idea lowers it by ln 0.22: the sharpest split I have. A dip at y+70 is barely heard (E3).

### Surprise (restated)
E2 as a simulation: channel at h+ = 140 driven only within h/2 of the wall gives S+ at y+ 10 to 40 above the high-Re channel by **ln 0.18 ± 0.06** (my two forms give 0.178 and 0.180; they share the kernel, so the ± is my judgement, not their spread). The first card's damping prediction (+0.13 ± 0.06 at y+30, loudness damped above y+40 at Re_tau 1300) stands for F9; I did not recompute it for F15.

### 7. Count of formula × condition comparisons with data
Round 1: about 270 (about 22 forms on up to 9 conditions, plus about 70 kernel evaluations). Round 2: about 150 (12 forms on 8 conditions, the by-height tables, controls). **About 420 in all**, an estimate from the runs, not a logged count.

## What would kill each form, and the core
- **F16:** simulations in which the near-wall shortening at low Re grows from y+ 5 to 40 by more than the run scatter for a reason other than its width; or a plate at low Re with no rise where F16 gives +0.02 beyond the scatter (it is close to this already); or a derivation that no fixed wall-unit width near 25 can exist.
- **F15:** E2 simulated with a rise below 0.05; or the near-wall layer unchanged when the loudness above y+40 is damped; or a proof that the pipe's shortening at equal stress has no part that depends on Re_tau alone.
- **F9, F6 (share height by height):** the unevenness already counts against them (spread 0.53 against 0.03 at channel 109).
- **The pipe:** already against every form with honest geometry (+0.05 or 0.00 against +0.12).
- **Core:** a layer below y+40 that keeps its length whatever surrounds it.

## New forms this round, with fate (the 22 of the first card stay)
| form | what | fate |
|---|---|---|
| F10 "amp" | coherent sources, amplitudes add | weak in channel (+0.03) |
| F11 "lot" | F9 with sources silent below 40 (from Noemi) | even; twice the rise |
| F12 "band" | one factor over the band (from Astrid), area weight | even; rises like F9 |
| F13 | share = wall coefficient of Phi | collapses to laminar |
| F14 "circ", "bandc" | image problem in a circle | pipe rise 0 |
| F4i "intlot" | share on viscosity, smallest lot | a dial: H 25, 40, 60 gives +0.07, +0.21, +0.50 |
| tens | F9 with the ring field equation | pipe half |
| F15 "tensb" | tens with the band factor | handed in first |
| **F16** | screened equation, fixed width (from the archive's relative) | **handed in** |

30 forms in all.

## QUESTIONS FOR THE LIBRARIAN, and to colleagues
1. Has a pipe-against-channel difference at equal stress been traced to any one term of a simulation's budgets near 181 (pressure-strain, wall echo)?
2. To Leila: with sound and images I get no pipe effect. If your emission gives it, I would borrow it, but I see no way to make it a loudness.
3. To Astrid: my band factor and yours differ only in where the number comes from. Does your ration give a different factor on E2?

## Files read, solves, slips
Read in addition: second_round.md, the new packet lines and table, starter.py, parts of the_book.md, power_ration.md and the_deductible.md, and a text search of the librarian pages (a few lines on ring geometry seen). No closed file. Solves this round: about 470 profiles through the starter (about 175 in one run of the committed script) and about 25 plate profiles outside it (the starter has no plate; same closure on the file's stress). No row-guard stop this round.
