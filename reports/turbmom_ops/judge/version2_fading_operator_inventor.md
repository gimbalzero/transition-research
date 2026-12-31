INVENTOR REPORT  blocker=fading operator H  commit=5dbafc394718c8a1042ab30d44677975bf0b8285
Everything here is a candidate, screen-grade, unjudged. No flow data used.

SUMMARY
1. "A swirl is torn when its size is changed": commutator of transport with the wall's own size operator. Exact zeros for carrying and turning, finite, no cut. Best.
2. "Stretching at the swirl's own span": longitudinal stretching. Exact zeros; the span rule moves the factor a lot.
3. "Fading belongs to the trio": keep the average joint. Cleanest physics, costly, one stability doubt.

## What I would change in the demands
- **2+3+4 cannot be met by a pointwise conversion rate.** With Kelvin transport, M u = Q £_a u vanishes exactly for every rigid a, no subtraction needed. But div(£_a u) = 2 S_a:grad u + u·lap a is linear in the strain of a, and small swirls carry unbounded strain: the same p^(2/3) divergence. So H must measure something nonlocal at the swirl's size, or be joint.
- **Demand 6 looks too strong** (my argument; check it). -<uv> ~ y^3 needs only no slip and continuity. At the wall the eta equation gives 2 nu eta_2 = -N_eta(0). A model source ~y keeps eta_2 = 0 and changes the next coefficient, eta_3 (a higher order of <ww>, <uu>). The y^2 law is a high-order accuracy demand, not an admissibility one. Also: the same-smoothing receiver A^T destroys the y^2 of the givers unless A preserves it, so 6 pulls against conservation.
- **Demand 5** ("factor an output") is not enough: the factor follows the unforced choices (numbers below).
- **Scalar per swirl:** defensible only if it measures an intrinsic property (size, stretching), not the change of the field. The exact object is per trio.

## CANDIDATE 1: size change (best)
**Core.** Carrying and turning a swirl leaves its size alone. Only tearing changes it. A swirl forgets at the rate its surroundings change its size.
**Mechanism.** Kelvin: the surroundings a carry the swirl's circulations, M_a u = P(omega_u x a) (no derivative of a, so small swirls can't blow up through turning). "Size" is read by the wall-bounded flow itself: Lambda = (Stokes operator)^(1/2), no slip included. The change of size per unit time is the commutator [ln Lambda, M_a]u. If a is a symmetry motion of the domain, M_a commutes with Stokes and the commutator is zero. ln is the choice that needs no unit of length.
**Forms** (3 tried, C = [ln Lambda, M_a]):
- A, white stirring: H = sum over a of C†C tau_a, tau_a = 1/h of the stirring swirl.
- B, frozen: H = (sum C†C)^(1/2). No time needed.
- C, triad time: tau = 1/(h_a+h_k+h_q), the page's own rule.
No walls (script k.py beside this report, grids 48 and 96 agree to 3 digits; Ko from the page's flux factor): A: h = 1.59 e^(1/3)k^(2/3), Ko 2.89. B: 4.90, Ko 5.08. C: 0.82, Ko 2.07. B fails physically: 58% of its rate comes from swirls over 30 times smaller, whose fast change it freezes. Repair = A or C.
**Field form.** On a 1-D profile: per wall-parallel wave, the Stokes eigenmodes in y; C = lnL_q G - G lnL_k, G the Gaussian transport matrix, a from the current R(y,y'). No label, no distance to wall, no cut. Any geometry has a Stokes operator, so several walls need nothing new.
**Choices:** size means length (area instead doubles h); ln (relative powers Lambda^alpha with alpha < 2/3 also converge); Kelvin transport; which time; mean shear stays in L, not in a. No constants.
**Demands:** 1 met in a truncated Stokes basis (H >= 0); the continuum no-slip domain is unknown (H is only of order 2/3). 2 met. 3 met (p->0: rotation gives q-k perpendicular to k). 4 met without walls (computed); walls unknown. 5 met, factor choice-dependent. 6 not met. 7 met.
**Weakest point.** Ko is 2.07 to 2.89, against the page's 1.34; it moves 40% with the time rule. Only khat·S·khat counts: stretching that keeps size is invisible.
**Cheapest kill** (under 1 min): extend turbmom_v2_wall_squeezing.py to C for one pair of waves; if ||Cu||^2 summed over modes grows with N, or H u is singular at the wall, form dies.
**Core dies** if size change is not finite between walls in any reading.
**Published:** ln-size change by large-scale strain is wave-number-space diffusion / ray (WKB) theory of nonlocal interactions (e.g. Nazarenko, Kevlahan & Dubrulle 1999, J. Fluid Mech. 390, 325; from memory). The Stokes-commutator form: not found, search shallow.

## CANDIDATE 2: stretching at the swirl's own span
**Core.** Tearing is two parts of one swirl being pulled apart or pushed together. Rigid motion never changes a distance.
**Mechanism.** For points x, x' of a swirl, (a(x)-a(x'))·rhat is exactly zero for any rigid motion. Its mean square over r^2, D_L/r^2, is the stretching felt at span r. Small surrounding swirls average out (D_L stays bounded); large ones act through their strain.
**Forms** (4):
- a: h^2 = D_L/r^2 at r = pi/kappa, kappa^2 the swirl's Stokes Rayleigh quotient.
- b: the same averaged with weight exp(-kappa r)/r.
- c: h^2 = <S:S> of the part of a below the swirl's Stokes eigenvalue (sharp cut).
- d (tried, fails): weight = the swirl's own correlation |R(x,x')|. A plane wave does not decay, so the average runs to infinite separation and h -> 0.
No walls, Ko: a 1.99, b 3.66, c 2.75 (inertial-range arithmetic, same flux factor).
**Field form.** Pair points along segments inside the fluid (in an annulus: a choice), or form c by projecting on Stokes modes, which is the cheapest and handles any walls.
**Choices:** span or cut; norm; rms (frozen) time. No data constants.
**Demands:** 1 met (scalar per Stokes mode). 2, 3 met. 4 met by scaling; walls unknown. 5 met, factor is mostly the span rule. 6 not met. 7 met numerically, but the span is a free number in disguise (pi).
**Weakest point.** Ko 1.99 to 3.66 from the span rule alone; choosing among them by outcome would be tuning.
**Cheapest kill:** made-up a between walls; check D_L/r^2 stays finite as both points approach the wall and compare a, c across k p. Differences that vary with y mean the choice reshapes the profile.
**Published:** form c is Pouquet, Lesieur, André & Basdevant 1975 (J. Fluid Mech. 72, 305), used by André & Lesieur 1977 with a coefficient set to another theory's value. A structure-function rate appears in https://arxiv.org/pdf/2511.00669 (not read in full).

## CANDIDATE 3: fading belongs to the trio
**Core.** The three swirls live in the same surroundings. Forget them jointly; averaging each alone and multiplying is what invents sweeping.
**Mechanism.** One random surrounding motion stirs all three. Any motion that leaves their interaction unchanged cancels in the joint average, by invariance, with nothing subtracted by hand. In H1+H2+H3 (each >= 0) no such cancellation is possible. So the object is D3, positive, symmetric in the legs; exchange uses D3^(-1) or a root of it. A leg-symmetric D3 keeps the cyclic identity, so Kraichnan's random coupling with coupling D3^(-1/2)Gamma stays realisable and conserving (argument, unchecked; the ordering against the covariances is a choice).
**Forms** (3):
- a, shape diffusion: three fluid points moved by common noise; velocity components measured in the frame of the triangle. A true Markov generator: positive, zero on rigid motions. Frame is undefined for collinear points.
- b, triad-space: D3 = -<(M1+M2+M3)^2>, forward Kelvin transport. Translation and the large-scale turning cancel.
- c, frozen: exchange time = sqrt(pi/2) D3^(-1/2); no self-consistent time.
**Field form.** Acts on C(y1,y2,y3) with a's two-point R; the step-3 equation with D3 for H+H+H. Several walls: unchanged. Needs iterative triad solves.
**Demands:** 1 form a yes, b unproven. 2 met. 3 a met; b met for large a. 4 unknown. 5 dimensionally met, factor not computed. 6 unknown. 7 met.
**Weakest point.** For Kelvin/vector transport by a field of Kolmogorov roughness (exponent 4/3), pair moments can grow: the Kazantsev-Kraichnan dynamo sets in above exponent 1 (Kazantsev 1968; Vergassola 1996, Phys. Rev. E 53, R3021; from memory). Then D3 is not positive. Cost: three heights.
**Cheapest kill:** truncated Fourier triads, build b as a matrix, find its lowest eigenvalue.
**Published:** Kraichnan passive-transport model; transport noise (Holm 2015, https://arxiv.org/abs/1410.8311); joint Lagrangian closures (Kraichnan 1965; Kaneda 1981); tetrad models (Chertkov, Pumir & Shraiman 1999).

## Earlier work of ours
Searched derivations, results, ideas, ledger, prior_art, novelty, first_principles for: commutator; Stokes operator/eigen; longitudinal increment; relative dispersion; three-point/tetrad; Pouquet; Kazantsev/dynamo; Lie derivative; strain of larger. Relevant hits: Pouquet in lineD_theory/agent_report_prior_art_B_cambon_edqnm.md; strain of larger eddies in DERIV_CHANNEL_CLOSURE 5.2 (strain independent of outer size in the log layer, which favours 1 and 2); Stokes operator only in other roles. No hit for longitudinal increments or Kazantsev.

## Not checked
No wall computation. Candidates 2 and 3: no script (2's numbers are hand arithmetic). Literature from memory except the two links. Measured Ko is known to me, so none of the Ko values is blind.
