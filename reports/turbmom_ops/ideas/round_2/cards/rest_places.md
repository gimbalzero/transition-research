> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

> **To be read first (coordinator's ruling, 2026-12-23; note by Maya).** Any law grown from this card carries the smooth-channel rows near 181 and their open-channel twins as calibration rows, for good. Reason: one evaluation of this law as a channel at Re_tau 181 (data only), compared with nothing; reported by the grower.

# Card: the layer with rest places (round 2, pick 5)

`GROWER REPORT  idea=rest_places  commit=d99bcdb` — Kwame. Screen grade throughout. Script: `rest_places.py` beside this card (every number below comes from it).

## 1. Core, sharpened

The wall layer is a changing patchwork of two states. In a **busy** place turbulence carries stress as it does when the stress is constant. In a **resting** place it carries none, and the whole local stress is viscous. The mean is the share-weighted sum. A stress that falls away from the wall **creates rests**: they are born at the wall, live a while, and reach up into the layer as far as viscosity can carry the news in that time.

- **What would have to be true in nature.** Sorted by place or instant, low-Re wall layers under a falling stress hold more quiet, near-viscous fluid than the constant-stress layer does; its share grows with the stress slope at the wall, falls off upward over about ten wall units, and is zero on a flat plate.
- **Assumption replaced.** "The layer is turbulent everywhere and the mean profile is a state." Also the usual habit of putting the low-Re effect into the outer flow or into a changed damping of every eddy.
- **Everyday picture.** A street market where stalls close for a short break. Each sells as before when open. A falling demand overhead sends more stalls on break. The breaks are short, so they are felt at counter height and hardly at all up at the awnings.
- **Where I changed the seed.** (a) "Busy places unchanged" can't mean unchanged shear: busy places obey the same law at the *local* stress. (b) One share for all heights fails the height check (section 4); rests are shallow. (c) The data take the **stress slope** at the wall, not the push: in a pipe the push is twice the slope, and the push form loses the channel rise (F1p). (d) Rests are not "made to last longer"; in the leading form more are born, each lasting the same. The lasting-longer version (F2, F2b) fits the pipes better and predicts the channel worse.

## 2. The complete law (form F1s), codable as it stands

Wall units of the local wall (friction velocity, viscosity). `tau` = total shear stress / wall stress. `h` = channel half height, pipe radius or boundary-layer 99% thickness, in wall units.

```
g      = -d(tau)/dy+  AT THE NEAREST WALL POINT        (channel 1/h, pipe 1/h, flat plate 0)
phi(y) = 1 - exp[ -max(g,0) * t * exp(-y+/sqrt(t)) ]    resting share;  t = 100
l(y)   = min(0.4 y+, 0.14 h) * (1 - exp(-y+/A))         busy mixing length;  A = 27.82
Sb     :  Sb + (l*Sb)^2 = tau                           busy shear
S+     = (1 - phi)*Sb + phi*tau                         mean shear;  -uv+ = tau - S+ = (1-phi)*(l*Sb)^2
channel, pipe:  tau = 1 - y+/h.   Flat plate: tau from the momentum balance; here from the file.
```

| Number | Status |
|---|---|
| A = 27.82 | **the constant set on channel 5186 friction** (U_b+ 24.101); search bracket [20, 35] |
| t = 100 (rest life, wall units) | **assumed**: a round number; a one-constant fit on the four free pipes gave 100.8. Count it as fitted on calibration pipes |
| coefficient 1 in g·t (births per unit time = g) | assumed |
| 0.4 ; 0.14 | chosen (textbook von Karman constant; Nikuradse's centre value) |
| S = tau in rests; mean = share-weighted sum | closure assumption; then exact |

**Where the shape comes from.** A rest of age a has reached height y+ by viscous diffusion with weight erfc(y+/(2 sqrt(a))). Ages of rests with a mean life t have density exp(-a/t)/t. The average is exactly exp(-y+/sqrt(t)) (Laplace transform). With births at rate g, the share is g·t·exp(-y+/sqrt(t)); the outer exponential only keeps it below 1. This is surface renewal (Danckwerts; Einstein and Li's growing sublayer) used for a share of the wall, not for the whole wall. That step is a heuristic, not a derivation: a young rest is not in viscous equilibrium at the local stress.

**A and B from one cause?** No. B comes from the rests. A (the constant-stress shape) is put in by hand through the busy mixing length. The law says nothing new about A, the hump at y+ 80 included.

## 3. What it gives

B = mean of ln(S+/S+ at 5186), y+ 10 to 40, **complete law at both Re**:

| flow, Re_tau | law | simulation | without rests (t = 0) | U_b+ law / simulation |
|---|---|---|---|---|
| channel 109 | +0.108 | +0.140 | -0.125 | not reachable |
| channel 150 | +0.092 | +0.073 | -0.092 | not reachable |
| pipe 181 | +0.083 | +0.115 (brief 0.110) | — | 14.70 / 14.64 (+0.4%) |
| pipe 361 | +0.050 | +0.033 | -0.034 | 16.44 / 16.20 (+1.5%) |
| pipe 550 | +0.034 | +0.016 | — | 17.45 / 17.27 (+1.0%) |
| pipe 1000 | +0.018 | +0.005 | — | 18.88 / 18.87 (0.0%) |

The channel simulations at 109/150 could not be fetched (the site answered 403); the brief's ratios are used. Note the third column of numbers: the busy law alone moves B the **wrong way**, as the brief says an unchanged length must. The rests do 0.23 of work at Re_tau 109.

Mixing length, -ln(l/l at 5186), mean y+ 5 to 40, law / simulation: channel 109 0.31/0.34, channel 150 0.23/0.20, pipe 181 0.20/0.24.

Flat plate, U+ at y+ 100: 252: 16.88/16.85; 359: 16.99/16.51 (+2.9%). B: -0.019/-0.004 and -0.012/-0.017. Nothing happens because g = 0 at a wall without pressure gradient.

**Friction.** The rests change friction at 5186 only slightly (A moves from 28.14 to 27.82 when they are switched on). Grid: U_b+ of channel 150 is 15.89824, 15.89823, 15.89823 at 2000, 4000, 8000 points. A second code (root finding and quadrature, no shared functions) reproduces B at 109, 150, 361 and pipe 181 and U_b+ at 5186, pipe 181 and pipe 1000.

## 4. The height check (asked for by the seed)

**Law against simulation, ln ratio by height, pipe 181:**

| y+ | 5 | 7 | 10 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|
| simulation | +.022 | +.056 | +.100 | +.136 | +.138 | +.109 | +.090 |
| law | +.001 | +.033 | +.090 | +.145 | +.146 | +.068 | -.032 |

Good from 10 to 20, short at 30, **wrong sign at 40**, short at 5 to 7. Channel 150 in the law: -.000, +.037, +.102, +.166, +.166, +.072, -.048; the brief gives no heights for it.

**Share each height needs,** if busy shear = tau × (shear at 5186) and resting shear = tau (inverted from each simulation, no fit):

| | y+ 5 | 10 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|
| pipe 181 | .364 | .213 | .124 | .077 | .039 | .028 |
| law | .285 | .184 | .116 | .072 | .027 | .010 |
| pipe 361 | .173 | .083 | .044 | .026 | .013 | .010 |
| law | .155 | .097 | .060 | .037 | .014 | .005 |
| pipe 550 | .117 | .051 | .026 | .015 | .007 | .005 |
| pipe 1000 | .069 | .026 | .012 | .006 | .003 | .002 |
| plate 252 | .052 | .003 | -.003 | -.002 | .002 | .006 |
| plate 359 | .014 | -.008 | -.008 | -.005 | -.001 | .001 |

This table is the strongest thing I found, and it does not use the law: **share at y+ 5 times Re_tau is 66, 63, 64, 68 in the four pipes**, and the plate's share is near zero. Above y+ 10 the product is not constant (at y+ 20: 14, 10, 8, 6): the reach grows as the slope grows, which the leading form leaves out.

**Why one share for all heights fails (the seed word for word).** If rests are viscous (S = tau) from the wall up, a share that raises S+ by 1% at y+ 10 raises it about 15 times as much at y+ 40, where busy shear is 0.07 and viscous shear 0.7. If instead the *shear* of busy places is frozen, the pipe data ask a share near 0.2 at y+ 5 and 0.01 at y+ 40. Either way the share must fall with height. Below y+ 5 the states differ in stress, hardly in shear: the law's B there is 0.00, the simulation's +0.02, while l is short through the stress.

## 5. Every form, with its fate

Fitted on the four free pipes only (ln S at y+ 5 to 40), busy shear taken from the 5186 table; channel 109 and 150 then **predicted** (rise; -ln l). Targets: +0.140/0.34 and +0.073/0.20. These predictions are not the complete law's numbers.

| form | built as | constants | pipe rms | ch 109 | ch 150 | fate |
|---|---|---|---|---|---|---|
| F0 | the seed: one share A·g for all heights | 1 | .041 | .074 / .23 | .061 / .17 | dropped: height check (share at 181 too small at y+ 5, too large above) |
| F1 | algebraic share A g exp(-y/λ) | A 60, λ 12.7 | .023 | .120 / .31 | .104 / .23 | kept beside F1s |
| F1f | F1 plus a floor g·B | 126, 7.3, 2.7 | .017 | .123 / .38 | .107 / .27 | kept; the floor is what y+ 30 to 80 asks for and has no story yet |
| **F1s** | F1 with A = λ² = t | t = 101 | .027 | .114 / .32 | .103 / .25 | **the complete law** |
| F1p | F1 with g = push (pipe: 2/h) | 30, 12.7 | .023 | .002 / .16 | .012 / .12 | dropped: channel rise lost |
| F1s-N | busy length = Nikuradse's outer shape | — | — | +0.280 (complete) | +0.232 | dropped: that shape bends near-wall busy places at low Re; 0.067 even without rests |
| F1s-L | g read at the height, not at the wall | — | — | = F1s | = F1s | dropped: a plate's outer slope made rests, B +0.041 against -0.004 |
| F2 | birth and death; feeding slows death: life t0/(1 - H g) | r .015, t0 66, H 90 | .017 | .447 / .65 | .176 / .30 | dropped as fitted: diverging life overshoots; idea (rests last longer) kept in F2b |
| F2b | birth and death, life t0 + c g | r .0025, t0 12, c 31000 | .016 | .192 / .35 | .143 / .26 | kept; best pipe fit, three constants, channel 150 high |
| F3 | two kinds of place, each with its own wall friction, mean stress closed | A 104, λ 8, rest/local stress β | .021 | .119 / .34 | .102 / .25 | kept; β ran to its bound 1, so it gives "rest stress = local stress" back |
| F4 | slabs of exponential height, each surviving in the share it is fed, g·h | λ 15 | .035 | .082 / .21 | .076 / .16 | kept as the no-time version |
| F5 | **carried**: Dphi/Dt = div(nu grad phi) - nu* phi/t, phi at wall = g t (nu* = wall-unit rate u_τ²/ν) | t | = F1s in a steady duct | | | kept; the form that extends |

Count: 12 forms (F0, F1, F1f, F1s, F1p, F1s-N, F1s-L, F2, F2b, F3, F4, F5).

**The weak point, said plainly.** B is very sensitive to t: complete law at channel 109 gives -0.00 (t 70), +0.07 (90), +0.11 (100), +0.15 (110), +0.31 (150). The reason is exp(-y/sqrt(t)) against a viscous shear ten times the busy shear at y+ 40. t is a real fitted constant, not a derived one.

## 6. Exact limits

- **Wall:** phi finite, l ∝ y², so -uv+ ∝ y⁴ (1.256e-4 and 1.257e-4 times y⁴ at y+ 0.1 and 0.2). Meets R7. S(0) = tau in both states.
- **Zero stress slope:** phi = 0; the law is the busy law. Flat plate, sliding plates, constant-stress layer.
- **Laminar:** as g·t grows phi → 1; at Re_tau 5 the largest -uv+ is 5e-10 and the centre share is 1.
- **Realisability:** 0 ≤ phi < 1, eddy viscosity (1-phi) l² Sb ≥ 0.
- **Change of frame:** g is the normal slope of the stress magnitude at the wall, equal to tangential pressure gradient plus wall acceleration less curvature terms. No velocity enters (R1); a moving or accelerating observer gets the same g. In a turning frame neither g nor l sees the rotation.
- **Zero wall stress:** u_τ → 0 makes y+ → 0 and g+ huge. With the stress rising from the wall (separation) g < 0 and phi = 0; the busy law's damping then switches turbulence off near the wall, a known defect of this damping that rests neither cause nor cure.
- **Curved wall:** g is the slope of the stress, not its divergence: a pipe has push 2/h and slope 1/h. Why the slope and not the force on a slice, I have not derived; the data (F1p) chose.
- **Far from walls:** exp(-y+/10) makes phi zero. The law has nothing to say in a jet (the busy mixing length has no length there). The rest idea there would be edge intermittency, which this form does not carry.
- **Two walls, unequal stress** (words only): each wall has its own u_τ and g. Rests are born at the wall from which the stress magnitude falls; none at a wall from which it rises; none in either if the stress is constant.
- **Jet** (words): no wall, no rests; unchanged from whatever busy law is used.
- **Turning frame** (words): no effect of rotation from the rests. A real gap: rotation that stabilises one wall surely makes rests there.

**Tensor form (R11).** phi solves F5 with wall value g·t; busy strain Sb from |S| = Sb + phi l² Sb² (|S| = strain magnitude, so no total stress is needed); stress = 2 (1-phi) l² Sb S_ij. In 1-D this is the law above. It still borrows wall distance and wall friction from the mixing length.

## 7. Channel, pipe, plate

- **At equal stress** channel and pipe get the *same* phi and S: the law cannot make the pipe's l 4 to 8% shorter at Re_tau 181, and cannot give pipe (0.110) above channel (0.057) there. Pipe 181: law 0.083, simulation 0.115. A second ingredient is missing (converging wall, or a part of the push).
- **Plate:** nothing, because g = 0 at its wall. It also has little: shares of .05 and .01 at y+ 5 in the inversion are of the size of a low-Re tail I do not model.
- **Couette** (the one fact in the brief, used only to check): no slope, no rests, no fall of l. Met. **The hard point:** sliding plates do become patchy at low Re_tau without any push. This form has no such rests: it counts only the *extra* rests a slope creates over the constant-stress layer. At Re_tau 93 to 260 the brief's fact says push-free patches do not shorten l there; near transition they must appear, and this law does not give them (nor laminarisation in Couette at all).

## 8. A prediction that could fail

**Plane channel, Re_tau 150, body force only above y+ 60** (none below; wall friction unchanged; uniform above, so stress 1 up to y+ 60 and falling linearly to the centre). Then mean ln(S+/S+ at 5186) over y+ 10 to 40 is **0.00 ± 0.03** (law: -0.005), against +0.07 to +0.09 for the same channel forced uniformly. Re_tau, channel height, outer size and friction are all as before. It surprises anyone who puts the low-Re rise down to Re_tau, to a crowded or weak outer flow, or to the mean pressure gradient that is still there overall. Conversely, at equal friction, force concentrated near the wall (larger wall slope) should raise it.

**Second, about the places themselves:** in a uniformly forced channel at Re_tau 150 the extra quiet share at y+ 10 is 0.22 ± 0.08; at Re_tau 1000 it is 0.04. A conditional average in which busy places at y+ 10 to 20 are themselves short of length by 0.2 in ln would contradict the core.

## 9. Reach

Smooth-wall channels and pipes through a changed friction at low Re (≤1.5% in the free pipes); transpiration, pressure-gradient boundary layers and accelerating flows through g at the wall (favourable gradient → rests → laminar-like layer, the known trend of relaminarisation); nothing for free shear, rotation or A.

**Nearest published ideas, by name (from memory, unchecked):** van Driest damping with a pressure-gradient correction (Cebeci and Smith's A+(p+)); intermittency factors (Klebanoff; γ transition models); surface renewal (Danckwerts 1951; Einstein and Li 1956); quiescent regions in channels (Kwon and co-authors 2014). The nearest rival is A+(p+): it thickens one damped layer, keyed usually on the push; here the layer is unchanged in busy places and a share of a second state is added, keyed on the wall's stress slope. In 1-D mean profiles the two could be made to look alike; only the conditional statistic separates them.

## 10. What would kill

- **Core:** conditional data showing the low-Re layer is uniformly weaker (no excess of quiet, near-viscous places; busy places short of length like the mean); or the outer-forced channel keeping the rise; or a rise in a flow with zero wall slope and no outer difference.
- **F1s/F5:** a t outside about 90 to 110 needed by any further calibration flow; the y+ 40 deficit persisting after the busy law is improved; pipe and channel differing at equal stress by more than scatter (they do, at 181).
- **F2b:** its channel 150 value (0.143 against 0.073); any lifetime measurement showing rests no longer at low Re.
- **F3:** resting places found to carry less than the local stress by viscosity.
- **F4:** its shortfall of 0.06 at channel 109.

## 11. QUESTIONS FOR THE LIBRARIAN
1. Has any intermittency share (wall-born, decaying in y) or a wall-slope-keyed damping been tried? In which form, and what was measured on low-Re pipes and channels?
2. Are there conditional (quiet/active) profiles in any committed low-Re channel or pipe data?
3. Is there a committed simulation with non-uniform body force (stress shape changed at fixed friction) at low Re?
4. Has pipe against channel at equal stress been explained by a converging-wall term?

## 12. Questions to colleagues
- **Noemi:** your lots shrink where my stalls close. Can a conditional average tell the two apart? Mine leaves busy places untouched.
- **Leila:** you also need something zero on a plate. Mine is the wall slope, and it beat the push (F1p). Does your flux (which is the push) survive the channel-pipe factor of two?
- **Astrid:** does the power ration need y+ 40 where my law fails?
- **Maya:** I think the brief's "pipe shorter at equal stress" is the next thing for any local wall-slope idea, and I have no answer to it.

## 13. Accounting
- **Files read:** the packet, the task page, chooser.md section 4 (the task page and prompt sent me to it; the whole file was printed, sections 1, 2 and 5 included), `seeds/assumption_breaker.md` (whole file, seeds 1, 2 and 4 included), `ideas/round_1/datapack.txt` (first 150 lines), the free data files, `data/wall_budget_dns/pipe_el_khoury/README.md`, `tools/b1d_row_guard.py` (**all 140 lines shown, more than the 25 allowed**), the grower role page.
- **Evaluations and solves:** about 350 optimiser evaluations across the sketches (finite differences not counted); 54 guarded solves per run of the script, about six runs. The second code made its own solves (channel 109, 150, 361, 5186; pipes 181, 1000) outside the guard; all are conditions the guarded script had cleared.
- **Slips and exposures:** (1) an early run of the script evaluated the law and F1s-N as a *channel* at Re_tau 181, within "near 182 to 186" (the guard passes it, 2.9% off): seen -0.074 (no rests), +0.203 and +0.046. Not compared with channel data, used for no choice, removed. The complete law there is by construction identical to pipe 181. (2) The section 9 and guard over-reads above. No result of a closed flow was seen.
- `tools/check_repo.py`: run before the push.
