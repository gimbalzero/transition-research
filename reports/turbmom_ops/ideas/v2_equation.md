# Version 2, the candidate equation on one page (2026-12-24, screen-grade, not judged, not solved)

> **Status 2026-12-24, about 02:00 UTC: this form is closed; the next is [the second form](v2_equation_2.md).**
> - **Judge: UNSOUND** as a derivation ([report](../judge/version2_equation_derivation.md)). The memory step is at least five choices, not one; the operator doesn't follow from the sentence; c is a chosen match to another closure, not derived for this one; H needs a projection the page didn't state and breaks an exact limit at the wall (the source of wall-normal vorticity vanishes as y², H doesn't).
> - **It misses its own demand on positive energy under shear** (`validation/turbmom_v2_positive_shear`, written before the run): from S/(e^(1/3)k^(2/3)) = 6 up, what some empty waves receive is clearly negative, worst for waves across the flow; the first miss, for helping spin, is within scatter at 3. A first run was discarded for a sampling fault, the demand kept.
>   **What this does and doesn't show:** the demand takes step 3 as settled at every instant. In that version energy can go negative. With step 3 followed in time, as written, an empty wave has no settled memory, and the received share needn't be positive for the energy to stay positive (identity in DERIV_LRA_T.md, 9.21). So negative energy in a state the full equation can reach is **not shown**, and positivity isn't shown either. The spin check has the same limit.
> - **Withdrawn below:** "the one assumption", "simplest form", c "follows from" the theory, the fading rates −0.09 to −0.20 (set by the height of the test box), "the older wall form grew here" (another operator, another test), and the December shear run as support (it left the shear out of step 3: a different equation).
> - **What may be claimed:** an unsolved candidate closure with no fit to flow data; a first response to spin at fixed spectrum; no growing single-leg memory mode in the inviscid constant-stress test for slope constants 0.2 to 2.
> - **Not closed:** the physical statement that three swirls lose joint memory as they are torn up, with spin and shear acting on that memory. A next form has to be positive and energy-conserving by construction, and has to state every choice.
>
> **The known three-way bind** (DERIV_LRA_T.md 9.23.9, wall layer, sketch grade): forms that keep energy positive and conserved had a memory 2.6 to 5.6 times too short; the form with the theory's memory lost positivity. Short because in those forms large swirls that merely *carry* small ones count as tearing them up.
> **Next form to write, on paper:** give the fading to the three-swirl exchange itself, not to the swirls, at a rate set by tearing (differences of velocity) and not by carrying. Then a model motion exists whose exact averages are the equation: positivity and conservation follow, and carrying can't shorten the memory. Kraichnan built models of this kind without walls (from memory; to be checked). Open: which rate at a wall, and whether it follows from anything or is one more choice.

Target (owner): one governing equation for 1-D flows, nothing fitted or tuned, every flow and speed. This page writes one down and lists what is missing. **It has not produced a velocity profile.** The parts are known; the wall form of the rate (step 4) is new to our record, its novelty unchecked.

## The equation
Mean flow U(y); u is the fluctuation; W the frame's rotation; e(y) the dissipation at height y; angle brackets are averages.
1. **Momentum (exact).** Viscous stress plus −<uv> equals the total stress the flow's driving and shape require (channel, pipe, Couette, open channel).
2. **Two-point energy and stress (exact).** For each wave along the wall, R(y,y') = <u u*> obeys
 dR/dt = L R + R L* + T + T*. L is the linear Navier-Stokes operator with no slip: carried by U, stretched by U', turned by W, viscosity, pressure removed exactly. T is the exchange between swirls, an exact sum of three-swirl averages C.
3. **Three-swirl averages (exact except the last term).** dC/dt = (L + L + L*) C + Q[R,R] − (H + H + H) C. Q is exact for the Gaussian part.
4. **The one assumption, in words: *three swirls lose their joint memory at the rate the energy passing down through their size tears them up; everything else that happens to them is exact.***
 As an operator: **H³ = −c³ ∇·( e(y) ∇ )**, the positive cube root. Without walls this is H = c e^(1/3) k^(2/3), the classical rate.
 c = 0.559 isn't fitted: it follows from the Kolmogorov constant 1.722 that the LRA theory derives (itself resting on that theory's assumptions).

Spin, shear, curvature (written in the matching coordinates) and moving walls enter through L, both in step 2 and in step 3. No switch, no wall function, no distance to the wall.

## Checked tonight, on paper

| Check | Script | Result |
|---|---|---|
| Energy passed down in a round state without spin equals the dissipation | `turbmom_v2_breakup_spin` | 1.010 (demand: within 2%) |
| Spin slows the passing down, from the equations: fraction 0.79, 0.28, 0.049 at 2W/(e^(1/3)K^(2/3)) = 1, 5, 30; as 1/W when fast | same | all four demands hold. Holds the spectrum fixed: a first response, not a steady state |
| Wall memory never grows, constant-stress layer without viscosity, 5 angles, slope constant 0.2 to 2, two grids | `turbmom_v2_wall_memory` | holds; slowest fading −0.09 to −0.20 u*k. The older wall form (LRA-T 9.10) grew here |
| Energy is neither made nor lost by T | not run for this form | exact by construction (T is linear in one symmetric C); the older code's identity tests passed |

Disclosed: the first run of the spin script gave 0.505 instead of 1: a factor 1/2 counted twice, found by the demand, corrected; the fractions are ratios and didn't change.

**Why not "pieces start round".** That assumption ([page](v2_round_pieces.md)) has a rate which can't feel spin in a round state, so spin alone would change nothing for ever. The equations say it does. In step 3 it does.

**Older evidence for the no-wall version** (13 December, screen-grade, frozen verdict FAIL): in uniform shear, same type of closure, rate cut off at the largest swirls. In the larger box shear stress −4%, production over dissipation −14%, one normal stress 76% off.

## What is missing, in the order it can kill the idea
1. **Positive energies.** With waves or shear in step 3, closures of this type can give negative energies. *Tested the same night for spin only* (`turbmom_v2_positive_energy`: an empty wave in round surroundings, five spins, five angles): what it receives is never negative, smallest ratio 0.64. (Settled memory only, see the status box.) **Open for shear, for lopsided surroundings and next to a wall.**
2. **The operator's form is a choice.** Other wall operators have the same no-wall limit (e placed elsewhere). The divergence form is the simplest, not the only one. If answers differ much between them, the assumption isn't sharp enough and a choice made by looking at data would be tuning.
3. **The largest swirls.** The rate assumes energy arrives from larger ones. The largest have none above them, so H is probably too fast there: in the memory test no swirl grows even briefly for a slope constant of 0.4 and up. The uniform-shear run used a rate cut off there, this form doesn't.
4. **Viscous layer (y+ 5 to 20).** Memory test not done there. Version 1 loses most there.
5. **Does it give the slope constant?** The older wall version gave 1.43 to 1.93, unconverged, against 0.4 measured. Nothing shows this one does better.
6. **Cost.** C depends on three heights and three waves: about 3 × 10^11 unknowns on a modest grid as written. An exact or controlled reduction is needed before it's a usable 1-D equation.
7. **Outside it as written:** rough walls (roughness must be resolved as shape) and supersonic heat flux (needs density and temperature). 20 of the 117 rows.
8. **Prior art** for step 4, not searched.

Under the owner's rule nothing long runs before the equation stands: items 1 to 4 come first, on paper or in runs of about a minute.
