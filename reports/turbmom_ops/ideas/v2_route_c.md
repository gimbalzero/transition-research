# Route C: linear dynamics across the layer, with a forcing law fixed once

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** paper design, 2026-12-22, for the judge; second version, after the prior-art check. Nothing was run. The injection and suction flow is left out on purpose (exposure rule).

## Answer
1. **The design is well defined and scale-free with three constants,** if the forcing law is tied to local dissipation and size and not to wall distance.
2. **Two proposed tests don't test what they seem to.** The log slope in Couette flow would come out the same as in the channel by construction. And the rolls' own motion (v, w) would be *identical* in Couette and channel flow for the same forcing; only the streaks they make can differ.
3. **Published evidence is against it where it matters.** The same equations without a cascade, solved with their own mean flow, overshoot the friction of *rotating plane Couette flow* by 19 to 66%.
4. **S-V2-1 does not kill it,** and does not help it in the pipe either.
5. **Our own record adds one more warning:** on the measured mean of the curved channel, long rolls are *unstable* with ordinary eddy damping. A forced steady state then doesn't exist.
6. **Odds of a full pass: under 1%.** I would run the first two steps only (channel, then Couette), because they are cheap and answer one real question: can linear dynamics alone give Couette's extra stress?

## a. The design

**Equations** for each pair of wave numbers (k_x, k_z), k_x = 0 included, about the mean U(y) with rotation Omega or curvature:

    dq/dt = L q - D q + f          exact: L, with shear, rotation, curvature, viscosity, no slip, pressure
    steady stresses: (L - D) C + C (L - D)^H + F = 0

**What form must D and F have to carry over in Reynolds number and to other flows?**

| Choice | Carries over? |
|---|---|
| D = eddy viscosity from the mean, nu_t = -uv/U' (used in the published models) | **No.** It is infinite or negative where zero stress and zero shear separate (N4): rotating and curved channels |
| F a function of wall distance y | In a log layer yes. With two different walls, or a core, "the distance" needs a rule about which wall: a label |
| F a free function a(y) solved from the channel's momentum | It fits the channel by construction. But an outer function of y/h fitted on the channel has no meaning in Couette flow |
| **D and F from local dissipation and local size** | **Yes.** No wall, no label, no viscosity |

**So the law is:**

| Piece | Form | Constant |
|---|---|---|
| damping of eddies of size 1/K at height y | c_d eps(y)^(1/3) K^(2/3), made symmetric as in `v2_nonlinear_part.md`, section 4 | c_d |
| strength of the forcing | a eps(y) | a |
| its spectrum in size | one peak at K L(y) = m, L = k^(3/2)/eps; isotropic; white in time | m |
| large sizes, spectrum's falling side | -5/3 | none |

**Three constants.** c_d from homogeneous shear, a and m from the plain channel. A viscous cut-off below y+ of about 50 needs more; it is left out, and nothing is claimed there.

### Three questions this design must answer (prior-art check, 2026-12-22)

**1. Which law transfers in Reynolds number without being solved again, and why?**
- The one in the table: strength a eps, size k^(3/2)/eps, damping c_d eps^(1/3) K^(2/3). It contains no viscosity, no wall distance and no outer length. In a log layer all three are the only forms that dimensions allow, up to the three numbers. So there it transfers in Reynolds number *by construction*.
- **Outside the log layer it is an assumption:** that the nonlinear term at a point knows only the local eps and k. The two Reynolds numbers of step 1 test it in the core.
- The published law did *not* transfer. Holford, Lee & Hwang fit the shape once, but solve the amplitude again, a whole function of spanwise wave number, from the known mean at every Reynolds number.

**2. What replaces the smoothing that makes the published solution unique?**
- One stress profile can't fix a function of wave number. **So nothing is solved for.** The law has no free function: its spectrum is given, and its strength is one number times eps. Uniqueness then means that three numbers are determined by the data, not that an inverse problem is well posed.
- *Changed from the first version of this page,* which solved for a_s(y) and checked it against eps. That is itself an inverse problem and could amplify errors. Now the stress is computed forward with one number a and compared with the required one.
- **There is no extra physical condition from energy.** In a steady state the net drain by the nonlinear term equals production. Where production equals dissipation, "right energy drain" and "right stress" are the *same* condition. The first version called energy a second test "for free"; that was wrong.
- *Which data fix which number:* c_d from homogeneous shear; a from the level of the stress in the channel; m from its variation with height. a and c_d are partly interchangeable, which is why c_d must come from another flow.

**3. How does the damping follow from what the model carries, not from a known mean?**
- k(y) = half the trace of the model's own C. eps(y) = the model's own local net drain. The strength a eps is part of that drain, so eps = d/(1 + a s), with d the local damping loss and s the local power of the forcing at unit strength; both positive. No eddy viscosity appears.
- The mean flow then follows from the momentum balance with the model's own stress. **The log slope is an output of c_d, a and m.** One of the three would be set by it, on the channel.
- *Open:* whether this loop has one steady state and whether it converges. Published authors did not attempt it ("too many possible choices"). The benched LRA-T is the only solve of this kind here, with 1.43 to 1.93.
- Steps 1 to 3 below use measured k, eps and mean, so **they do not test this loop.** Step 4 does.

## b. Closest published work

| Work | What it does | Result that matters here |
|---|---|---|
| Hwang & Eckhardt 2020; Holford, Lee & Hwang 2024 (arXiv 2305.15043; sections 1 to 2 read, results in part) | forced linear equations, eddy viscosity in D, **mean flow prescribed,** forcing solved from the channel's momentum. The later one fits its shape once at Re_tau 5200 and **solves the amplitude again at each Reynolds number.** The forward solve was not attempted | peak u/v ratio 13.9 and 3.5 against 2.7. For the best-fitting spectrum the shear stress is **only 0.4 of the simulation's** at equal energy. Channel only |
| Farrell, Ioannou and co-workers (restricted nonlinear, statistical state dynamics) | long waves nonlinear, the rest linear, own mean flow | own mean, no fitted forcing, but chosen streamwise modes. Couette at Re_tau 65: good (Thomas et al. 2014). Channel: slope 0.77 (Farrell et al. 2016); a log law only by choosing the modes (Bretheim et al. 2015) |
| **Tobias & Marston 2017 (JFM 810; read in part)** | quasi-linear and generalised, **rotating plane Couette,** own mean flow, no eddy damping, low Reynolds number | quasi-linear dissipation 16.0, 29.4, 26.9 against 11.6, 17.7, 22.7: **+38, +66, +19%.** In a steady state that is the friction. Cause given: too much mixing in the core at weak rotation. At stronger rotation (the middle case) the core's mean flow is good, yet the wall gradient, and so the +66%, is not. Much better when large scales interact nonlinearly in both directions |
| Nakashima, Luhar & Fukagata 2019 | resolvent of the spanwise-rotating channel, mean given | effect of rotation on given eddy types predicted at Re_tau 180 (abstract). No stresses |
| Illingworth 2020 | streamwise-constant response, molecular viscosity | Couette turns v into streaks 2 to 3 times as efficiently as the channel |
| Zare et al. 2017 | - | no white-in-time forcing can give the channel's stresses, with molecular viscosity |

**What would be ours:** a forcing law without wall distance or simulation spectra, fixed on one flow and moved unchanged to others, later with its own mean flow. Neither was found by the prior-art check (N2, low confidence). That is a protocol and one closure choice, not new dynamics.

## c. Does S-V2-1 already kill it?

| Assumption of S-V2-1 | Kept in C? | What changes |
|---|---|---|
| exact linear terms, S, A and Omega | yes | nothing |
| local, homogeneous | **no** | walls, axis and eddies of finite size. Matters for eddies with K R of about 2 to 8; at K R = 8 the azimuthal stresses move by 0.5 to 2% of the energy, and the change shrinks for smaller ones |
| one lifetime for all | **no** | large eddies live longer than small ones |
| isotropic start | yes, as forcing | nothing |
| rate blind to rotation | yes | nothing |

- **Not killed:** two of its five assumptions change, and the screen could not say which one broke.
- **No reason to expect a repair in the pipe:** for small eddies C is a sum of S-V2-1 cases with different lifetimes. Whether such a sum gets the swirl right is not known.
- **In favour:** the plain-pipe control of S-V2-3 used nearly this law (strength eps, size k^(3/2)/eps). The stress coefficient came within 12% of the simulation and u_r u_z/r varied by a factor 1.28 to 1.42 over r/R 0.3 to 0.7. So one number times eps gives the right stress there to about 20%. That is just outside step 1's line.
- **For channel, Couette and spanwise rotation S-V2-1 says nothing.**

**Also on record:** `LINSHAPE` (white forcing at all sizes, eddy viscosity): 0 of 10 planes. Its broken assumption, forcing equal at all sizes, is the one changed here. The benched LRA-T is a derived version of the same object; its log slope was 1.43 to 1.93.

## Three facts that shape the test (exact, or from committed runs)

1. **Log slope.** Where stress and dissipation are the same functions of y, the law gives the same equations in both flows. *So the log slope of Couette flow can't fail if the channel's is right. It is not used as a line.*
2. **Rolls.** For k_x = 0 without rotation the equations for v and w contain no mean flow (exact). With equal damping and forcing they are equal in both flows. Couette can differ in two ways only: its core has shear, so dissipation, forcing and damping are not small there; and lift-up acts across the whole gap.
   Rolls that feed themselves through wavy streaks are *not* in these equations.
3. **Instability.** With rotation or curvature v feels u, and long rolls can grow. Screen S-A, on the measured mean of the curved channel with the channel's eddy viscosity: the marginal factor is 0.24 to 0.64, so they are unstable for r_c/H 6 to 40. The damping would have to be 1.3 to 2 times larger. **Where that happens a test with the measured mean has no answer,** and only a solve with its own mean flow does.

## d. The decisive test, in steps. Each step runs only if the one before holds

Mean flow, k and eps from held simulations; no friction is predicted. **So a pass supports the law, not a score.** Constants: c_d fixed first, from homogeneous shear; a and m from step 1; then frozen.

| Step | Flow, held data | Holds if | Killed if | Odds |
|---|---|---|---|---|
| **1. Law exists** | plain channel, Re_tau 950 and 2000, y+ > 100 to y/h 0.8 | (i) with one a and one m for both Reynolds numbers, model stress over required stress stays within 0.85 to 1.15 at every height; (ii) a and m fitted on each alone agree within 10%; (iii) not fitted: the model's own k within 25% of the measured k it was given, and u/v, u/w rms ratios within 25% | (i) outside 0.7 to 1.4 anywhere; or (ii) more than 25% apart; or (iii) off by more than 50% | 15% |
| **2. Moving walls** | plane Couette, Re_tau 501 (Lee & Moser), nothing changed | (i) model stress over required stress 0.9 to 1.1, median over y/h 0.3 to 1; (ii) share of the stress carried by k_x = 0 at least twice the channel's | (i) outside 0.75 to 1.33; or (ii) not larger than in the channel | 30% |
| **3. Rotation** | Kasagi, Re_tau 150 and 300, both walls, y+ > 30 | (i) all eddies decay; (ii) stress ratio 0.8 to 1.25 at both walls | (ii) outside 0.6 to 1.67 at either wall. If (i) fails: no verdict, and step 4 is the only way on | 15% |
| 4. Own mean flow | steps 2 and 3 again, friction as output | new page, new lines | - | - |

- Between "holds" and "killed": undecided, and it stops there.
- **All three hold: under 1%.** Odds are conditional on the step before. A full pass is not more likely than that.
- *Why k in (iii):* the law is fed the measured k. If the model returns another one, it contradicts itself, and the loop of question 3 would drift away.
- **Not blind:** I have seen these profiles. The Couette and channel data are flows of benchmark rows; the friction values are not used. Each step counts as a screen in the register.
- *Step 3 is weak:* there is no log layer at these Reynolds numbers, and y+ > 30 lies partly where the law makes no claim.

**Cost on 4 cores,** from the 0.16 s per wave-number pair measured in S-V2-3, scaled with the cube of the resolution; two resolutions each:

| Step | Pairs x size | Time |
|---|---|---|
| 1 | about 1200 x 256 (Re_tau 2000), 1200 x 192 (950), five values of m | 3 to 6 hours |
| 2 | 1200 x 128 | half an hour |
| 3 | 1200 x 96, two cases | half an hour |

The operator is a plane version of the judged spectral pipe operator. It needs its own checks (a published stability limit, homogeneous limit) before step 1. **Before any result rests on it, a second code.**

## What I recommend
- **Steps 1 and 2, then stop and report.** If step 2 fails, linear dynamics with *this* forcing can't give Couette's extra stress, and N2's hopeful half ("across the layer the rolls come in") is refuted for this law.
- **Not steps 3 and 4** without a new decision: the published rotating-Couette result says the friction comes out 19 to 66% too high once the mean flow is free.
- **If the aim is a rule and not an answer to that question, don't run it at all.**

## Not checked
- The restricted nonlinear work on Couette flow, Nakashima et al. and Hwang & Eckhardt were not read in full. Tobias & Marston has no eddy damping and low Reynolds number; how much of the overshoot damping removes is unknown.
- Whether the symmetrised damping has unique octaves (`v2_nonlinear_part.md`: it doesn't). Half and double must be shown.
- Whether the rate c_d from homogeneous shear suits the channel.
- Free shear, density, roughness: no form here.
