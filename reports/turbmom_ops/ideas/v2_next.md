# Which routes to a 1-D rule are still open?

**Status:** survey of what is on record, 2026-12-22. No candidate is proposed, nothing was run, no score was opened. S-RENEW is added when it arrives. "Our shear" was taken as S k/eps 3 to 6; that holds for some of our flows only (see the table below). Odds are judgement.

> **Update, same day.** Route B was worked out in [v2_rapid_pressure.md](v2_rapid_pressure.md). It stopped at its stop rule: the exact part gives no closed expression, and the honest name for B is the published structure model of Kassinos, Reynolds and Poroseva. That model keeps the pipe turbulent
> at N = 1 with the fall of u_r u_z about right, and misses the swirl. A as well as Omega must be in every pipe statement. The rows and ranks for B below were written before that.

> **Couette bound (2026-12-22):** [v2_couette_bound.md](v2_couette_bound.md). Lift-up by the same rolls could be large enough for friction and uu, but can't give the extra ww (+0.8 at y/h 0.1).
>
> **Route A is written out in full in [v2_route_a.md](v2_route_a.md).** It finds no reason why A would beat the published elliptic-blending model on the stable wall or in Couette flow, and recommends not building it as version 2. **Closed on 2026-12-22** for the forms tried, after a refit with the size-dependent pair also failed ([screen](../b1d/screen_route_a.md)).

> **Route C is written out as a test design in [v2_route_c.md](v2_route_c.md).** Three constants, under 1% for a full pass; published rotating Couette results speak against its last step.

## Answer
1. **I find no route that I expect to reach a full pass.** Together: about 2%. The rows in question need several repairs at once, and no route covers rough walls (13 rows).
2. **The practical route (A) is buildable but has no new physics.** Against SSG/LRR-omega it offers cleaner constants and perhaps a better wall layer.
3. **Two gaps are backed by data from flows like ours:** pressure under rotation in the pipe (B) and rolls in Couette flow (C). Both are gaps we can name but not yet fill.
4. **The triad test (D) should not run now.** Neither outcome would change what version 2 does at walls. This replaces the recommendation in `v2_triads.md`.

## The open routes

| | (a) Assumption it changes | (b) Support **at our shear** | (c) What it must reproduce first; cost | (d) Odds |
|---|---|---|---|---|
| **A. Stress transport, constants from the calibration list only** | an eddy viscosity is enough. Production and Coriolis terms become exact | *For:* production is exact. In the channel at Re_tau 180 the slow term lies within 5 degrees of the stress over y+ 55 to 98, so a simple return term is not contradicted there. *Against:* at y+ 28 to 42 it is 10 to 20 degrees off | homogeneous shear without rotation, decay, then smooth channel and pipe, all with one set. Solver exists (`b1d_rsm.py`); a new fit needs a judged derivation. **Days of work, not of computing** | calibration flows met: 60%. More rows outside the list than SSG/LRR-omega: 35%. Full pass: under 1% |
| **B. Rapid pressure from the eddies' structure, not from the stress alone** | the rapid term is a function of the stress | *Exact:* it is not (N1). *Pipe, simulated:* pressure must cancel about 95 to 105% of the source of u_theta u_z, azimuthal shear included; the published term cancels 20%. S k/eps there is 5.2 and 6.4 at N = 0.5 and 1. | two numbers from one expression at N 0.5 and 1: that cancellation, and the higher loss of u_r u_z (13.5 against 6.9 per k/eps at N = 1). Data are held: **hours**, once an expression exists. None does | first step: 15%. Full pass: under 1% |
| **C. Two points across the layer, so rolls exist** | the stress is set at a point | *Exact:* the mean flow cannot feed Couette rolls. *Simulated:* at equal S k/eps and P/eps, Couette carries 1.84 to 1.92 times the channel's normal-stress anisotropy (screen-grade) | first a plain pipe whose stress follows the momentum balance: **S-V2-3 failed that at N = 0.** Then a log slope of 0.36 to 0.44. Cost not estimated: the forcing across the layer has no derivation yet | log slope: 20%. Full pass: about 1% |
| **C'. Rolls as an added mean-field on A** | the same, by a smaller step | the same for Couette. For curved walls the first such form left the convex wall's error in place (S-ROLL) | growth in Couette but not in the channel. An earlier check suggests the channel grows too (D81). Needs a ruling whether it counts as 1-D. **Hours to days** | 10% for that step |
| **D. Slow term from history or triads** | the slow term is a function of the present stress | *Exact:* it depends on history. *At our shear, weak:* from y+ 55 to 98 the rate ratio halves while S k/eps stays at 2.8 to 3.0, but transport and b change too | slow-term components in rotating shear (`v2_triads.md`): **about 2 hours of computing** plus code | that step: 35%. A usable wall rule from it: under 1% |

**Inside A, one choice matters more than the pressure terms.** The equation for the length or dissipation scale can reverse the drag trend of the rotating pipe: the same algebraic stress model gives falling friction on k-omega and the opposite on k-epsilon (published; read in part, prior-art report
`stress_closure_1d.md`). Our own data check found no clear fault in the dissipation equation on the stable wall (S-TERM2). So the evidence says "test it", not "change it".

## Could the calibration list include rotation?
- **Lawful?** Only with the owner's yes: SPEC section 9 fixes the list and says an addition needs the owner. Nothing in it forbids an elementary rotating flow: homogeneous shear, strain and rotation are "reported, never scored". It would have to be decided before the version is fitted.
- **Cost in blindness:** no row's data would touch a constant. But the rotation response would no longer be a prediction from flows without rotation, and the homogeneous rotating cases would stop being an independent check. The rotating rows' flows have been seen by us already.
- **Held data that qualify:** HOM12 b to d (contraction with rotation) and HOM14 (strain with rotation), experiments; Brethouwer 2005 (rotating shear, simulation, read from figures, Re_lambda 32 at the start, S k/eps 8.9 to 18, so mostly above our range). **Rotating decay: none held.** Published sets are listed in `v2_requirements.md`.

## The practical route against SSG/LRR-omega

| | SSG/LRR-omega (yardstick) | A |
|---|---|---|
| Production, Coriolis, swirl | exact | **the same** |
| Return and rapid terms | functions of the stress | **the same class.** R7's near-wall failure is shared |
| Where the constants come from | several flows. The SSG part was also tuned to linear theory of *rotating* shear | the calibration list only, no rotation |
| Smooth channel friction, Re_tau 180 to 2000 | +3 to +8% high | an elliptic wall layer has -2.5 to +0.3% (published models, not ours) |
| Rotating channel, Ro 0.45: friction velocity over its non-rotating value | unstable wall 0.86 against 0.96 simulated; stable wall not given in the report | elliptic wall layer: unstable 0.96 to 0.99; stable **0.41 against 0.61** |
| Round jet | SSG 0.112 against 0.086 to 0.094 measured | no reason to do better; the round wake is on our list, the jet is not |

- **What ours would have that it hasn't:** a true prediction of rotation, since no rotating case would touch the constants; and a wall layer with a better record in channels.
- **What it would not have:** any term that repairs the known misses. The published elliptic model in our solver gave -31% on the stable rotating wall at Ro 0.15, -59% in the pipe at N = 1 and -5% in Couette. Taking the rotating information *out* of the constants may well make the first two worse.
- **So A is a fair control, not a hope.** It answers one useful question: how much of the published models' rotation response was fitted? If the yardstick already misses the same rows by the same sign, that answer is worth less.

## Closed, and not to be reopened without a new derivation
- A finite scalar eddy viscosity, where zero stress and zero gradient separate (N4), and for swirl.
- Fixed or direction-only loss with isotropic return: S-RDT, S-V2-1, and the judge's runs. Turning factors and the Rayleigh-frequency rate.
- Rolls on the straight-channel eddy viscosity (S-A) and on the published stress model for curved walls (S-ROLL).
- LRA-T, births and hand-over from triads.

## What no route covers
- **Rough walls, 13 rows:** only the separate line `claude/b1d-rough-wall`. A, B and C have no form for them.
- **Supersonic walls, 7 rows:** each route needs an extra assumption on density and pressure.
- **All free-shear rows with one set:** published stress models miss at least one jet.

## Ranked by what our own flows need

| Flow (rows) | What is known to be missing | Route that addresses it |
|---|---|---|
| **Moving walls:** Couette (6), Couette-Poiseuille (18) | Couette: stress carried by rolls, or something that acts like it; published stress model -5%, all of it built in the core. Couette-Poiseuille: nothing examined on record | **C, C'** |
| **Rotating channel** (12) | stable wall: friction -31% and -41%. Near that wall production and Coriolis nearly cancel, so a small error in the pressure term decides. Which term is wrong: **the data can't say** (S-TERM2). Unstable wall: -6%, +5% | stable: **B, as a guess.** Unstable: C |
| **Curved channel** (10) | concave: -3 to -8%, rolls suspected. Convex: +8% when mild, -11 to -24% when strong, so one stronger or weaker factor can't repair it | concave: C, C'. Convex: B, as a guess |
| **Rotating pipe** (5) | pressure must cancel the Coriolis source of u_theta u_z *and* raise the loss of u_r u_z | **B** |

(Errors are of the published elliptic-blending model in our solver, off the rows, screen-grade. S k/eps by flow: next section.)

| Rank | Route | Reach | Why here |
|---|---|---|---|
| **1** | **B** | pipe shown; stable and convex walls guessed: 5 rows, at most 16 | the only gap with an exact reason, a measured size and held data. Missing: an expression |
| **2** | **C or C'** | 24 moving-wall rows, plus the concave and unstable sides: at most 35 | the widest reach, but blocked: the full form fails in a plain pipe, the cheap form has no source of rolls that spares the channel |
| **3** | **A** | the frame that B or C' would be built into | repairs none of these flows alone. Needed only once B or C' has something to put in |
| **4** | **D** | none of these flows named | nothing on record ties their misses to the slow term's history |

**No route covers all four. B and C' together would be needed, in A's frame,** and each has odds of 10 to 15% for its first step. That is why the total is about 2%.

## Where our flows really sit in S k/eps

`validation/turbmom_v2_shear_number.py` / `.log`: simulation profiles only, no scored friction value read, injection and suction flow not used. Medians; d is the distance from the wall over the half gap or radius.

| Flow | d 0.1 to 0.3 | d 0.3 to 0.7 | In 3 to 6? |
|---|---|---|---|
| Plane channel, Re_tau 950 and 2000 | 3.8, 4.2 | 3.5, 3.7 | yes |
| Plane Couette, Re_tau 500 and 2000 | 5.2, 6.1 | 5.2, 5.1 | yes, upper end |
| Rotating pipe, N 0.25, 0.5, 1 (axial and azimuthal shear together) | 4.8, 5.2, 6.4 | 4.6, 5.3, 6.7 | yes to N = 0.5; just above at 1 |
| Rotating pipe, N 2, 4 (the same) | 9.1, 11.7 | 10.1, 12.9 | **above** |
| Rotating channel, stable wall (two low-Reynolds simulations) | 12.5, 6.7 | 2.8, 2.8 | not shown by these bands, see the control |
| Rotating channel, unstable wall (the same) | 3.0, 2.3 | 1.6, 1.7 | **at or below** |
| Curved channel, convex, r_c/H 40 to 6 | *4.1 to 4.8* | *4.5 to 12.7* | mild: yes. Strong: above in the core |
| Curved channel, convex, r_c/H 3 | *7.0* | *18.5* | above |
| Curved channel, concave, r_c/H 40 to 3 | *3.7 to 2.9* | *2.4 to 3.4* | at or below |
| Couette-Poiseuille, main wall | *4.1 to 5.0* | *3.4 to 4.1* | yes |
| Couette-Poiseuille, the other wall | *7 to 19* | *5 to 10* | can't say, see below |

*Italics:* the source gives no dissipation; the value is k/|uv|, which equals S k/eps where production equals dissipation. Where dissipation is known this is off by at most 14% in channel, Couette and non-rotating pipe flow, by 17% in the pipe at N = 0.25, but in the rotating channel it is too high by up to 1.6 times on the unstable side and by 3.6 to 4.9 times in the core of the stable side. So the concave wall may lie lower than shown. **It means little near a point of zero shear stress,**
which is where the other wall of Couette-Poiseuille flow and the strongly curved convex core lie. The rotating channel is Kasagi's, whose numbers may not be stored here; only these medians are quoted.

**What it says**
1. "Our shear is 3 to 6" holds for the plain channel, Couette flow, the pipe up to about N = 1, mild curvature and the main wall of Couette-Poiseuille flow.
2. **The unstable side of the rotating channel is at 3 and below.** For the stable side the first version said "above 6". **That was not earned** (judge): so close to the wall a channel without rotation is above 6 too. The control below replaces it.
   *Control:* the source's own non-rotating runs at the same Reynolds numbers, medians at equal y+ in each wall's own units.

   | y+ | 20 to 30 | 30 to 45 | 45 to 70 | 70 to 110 |
   |---|---|---|---|---|
   | not rotating, Re_tau 150 | 6.4 | 3.8 | 2.9 | 2.6 |
   | **stable wall,** its own Re_tau 116 | 11.8 | 8.5 | 2.8 | past zero shear |
   | not rotating, Re_tau 298 | 6.3 | 4.0 | 3.2 | 3.1 |
   | **stable wall,** its own Re_tau 234 | 10.7 | 7.6 | 5.8 | 4.4 |

   **Rotation about doubles S k/eps on the stable side up to y+ 45** (1.7 to 2.2 times), and at the higher Reynolds number still raises it 1.8 and 1.4 times farther out. Above 6 it is only below y+ 45. There is no log layer in either run, so nothing follows for the benchmark's Reynolds numbers.
   Evidence at high shear bears on the stable wall's inner layer; more than that is not shown.
3. **B's pressure gap sits in the right range:** the pipe at N = 0.5 and 1 is at 5.2 to 6.7, azimuthal shear included.

## What I would do next, in order
1. **Wait for the yardstick and S-RENEW.** If the yardstick misses the same rows with the same sign, A alone is not worth building.
2. **Derive for B:** one rapid-pressure expression that gives both pipe numbers. Test it first on the held pipe data, then on the convex wall, before any solver.
3. **C' only after** a source of rolls is found on paper that is large in Couette flow and small in the channel.
4. **If these yield nothing,** report the class limit: which 1-D rows a one-point rule with constants from smooth flows cannot reach, and why. Today I think this the likeliest result.

**Seen while writing:** screen results named above; published model errors in the prior-art report, the rotating channel at Re_b 31600 included (a benchmark flow). Used only to describe published models.
