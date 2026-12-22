# Which routes to a 1-D rule are still open?

**Status:** survey of what is on record, 2026-12-22. No candidate is proposed, nothing was run, no score was opened. S-RENEW is added when it arrives. "Our shear" is S k/eps 3 to 6. Odds are judgement.

> **Update, same day.** Route B was worked out in [v2_rapid_pressure.md](v2_rapid_pressure.md). It stopped at its stop rule: the exact part gives no closed expression, and the honest name for B is the published structure model of Kassinos, Reynolds and Poroseva. That model already comes near both pipe numbers
> at N = 1, and misses the swirl and the energy. The rows and ranks for B below were written before that.

## Answer
1. **I find no route that I expect to reach a full pass.** Together: about 2%. The rows in question need several repairs at once, and no route covers rough walls (13 rows).
2. **The practical route (A) is buildable but has no new physics.** Against SSG/LRR-omega it offers cleaner constants and perhaps a better wall layer.
3. **Two gaps are backed by data from flows like ours:** pressure under rotation in the pipe (B) and rolls in Couette flow (C). Both are gaps we can name but not yet fill.
4. **The triad test (D) should not run now.** Neither outcome would change what version 2 does at walls. This replaces the recommendation in `v2_triads.md`.

## The open routes

| | (a) Assumption it changes | (b) Support **at our shear** | (c) What it must reproduce first; cost | (d) Odds |
|---|---|---|---|---|
| **A. Stress transport, constants from the calibration list only** | an eddy viscosity is enough. Production and Coriolis terms become exact | *For:* production is exact. In the channel at Re_tau 180 the slow term lies within 5 degrees of the stress over y+ 55 to 98, so a simple return term is not contradicted there. *Against:* at y+ 28 to 42 it is 10 to 20 degrees off | homogeneous shear without rotation, decay, then smooth channel and pipe, all with one set. Solver exists (`b1d_rsm.py`); a new fit needs a judged derivation. **Days of work, not of computing** | calibration flows met: 60%. More rows outside the list than SSG/LRR-omega: 35%. Full pass: under 1% |
| **B. Rapid pressure from the eddies' structure, not from the stress alone** | the rapid term is a function of the stress | *Exact:* it is not (N1). *Pipe, simulated:* pressure must cancel 92 to 108% of the Coriolis source of u_theta u_z; the published term cancels 10%. (S k/eps there was not checked.) | two numbers from one expression at N 0.5 and 1: that cancellation, and the higher loss of u_r u_z (13.5 against 6.9 per k/eps at N = 1). Data are held: **hours**, once an expression exists. None does | first step: 15%. Full pass: under 1% |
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

(Errors are of the published elliptic-blending model in our solver, off the rows, screen-grade. S k/eps was not checked flow by flow.)

| Rank | Route | Reach | Why here |
|---|---|---|---|
| **1** | **B** | pipe shown; stable and convex walls guessed: 5 rows, at most 16 | the only gap with an exact reason, a measured size and held data. Missing: an expression |
| **2** | **C or C'** | 24 moving-wall rows, plus the concave and unstable sides: at most 35 | the widest reach, but blocked: the full form fails in a plain pipe, the cheap form has no source of rolls that spares the channel |
| **3** | **A** | the frame that B or C' would be built into | repairs none of these flows alone. Needed only once B or C' has something to put in |
| **4** | **D** | none of these flows named | nothing on record ties their misses to the slow term's history |

**No route covers all four. B and C' together would be needed, in A's frame,** and each has odds of 10 to 15% for its first step. That is why the total is about 2%.

## What I would do next, in order
1. **Wait for the yardstick and S-RENEW.** If the yardstick misses the same rows with the same sign, A alone is not worth building.
2. **Derive for B:** one rapid-pressure expression that gives both pipe numbers. Test it first on the held pipe data, then on the convex wall, before any solver.
3. **C' only after** a source of rolls is found on paper that is large in Couette flow and small in the channel.
4. **If these yield nothing,** report the class limit: which 1-D rows a one-point rule with constants from smooth flows cannot reach, and why. Today I think this the likeliest result.

**Seen while writing:** screen results named above; published model errors in the prior-art report, the rotating channel at Re_b 31600 included (a benchmark flow). Used only to describe published models.
