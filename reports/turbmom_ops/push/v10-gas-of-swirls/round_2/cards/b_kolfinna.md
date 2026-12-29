GROWER REPORT  idea=B "Those who meet again were never strangers"  commit=3ed884738f6fd33e5f1ea5c27b5f7c3883418bf4

**State: PARKED on a missing derivation** (below). Screen-grade. D = derived, C = checked by program, G = guessed, L = literature (not read in full).

## Core, sharpened
Two swirls stay dependent through what their fluid has in common. With viscosity a parcel has no single past, only a spread of places it came from; "shared fluid" is the overlap of two such spreads. The crowd widens and tangles them, and so hides the dependence in averages.
Picture: two cups poured from jugs once poured into each other. Carried: where each place's fluid came from and how it was stretched. Given up: any single past. Must be true in nature: moving fluid without regard to what it carries is wrong by a definite amount.

**Where identity stops, and disagreement with the seed.** "Only viscosity destroys it" is too strong. In a rough (high-Re) flow the spread of pasts stays wide as viscosity goes to zero (L: spontaneous stochasticity), so making viscosity smaller need not lengthen the memory. Also: in a Galerkin wave set there is no carried material (Kelvin/Cauchy fail; L, not checked), so exact answers on small nets cannot test this core. Pressure makes places dependent with no shared fluid: it acts on u through the projection and through the paths, so the core is about impulse/vorticity, with velocity read off.

## First question: does it close on less than the whole history?
**For one given flow: yes (D).** u = P m, m = E[(grad A)^T u_s(A)] (A = backward map along noisy paths; Constantin-Iyer, L). m obeys dm/dt + u.grad m + (grad u)^T m = nu lap m. No history: the present field is all of it. With M = E grad A, N = E u_s(A), m = M^T N + R and
 DN = 0, DM + M grad u = 0, DR + (grad u)^T R = 2 nu sum_k (d_k M)^T (d_k N), R(s)=0, D = d/dt + u.grad - nu lap.
R is the dependence of "how it was stretched" on "what it carried", made by viscosity only. (Stated in arXiv:2608.16915; rederived.)
C (`ledger.py`, exact shear flow, nu k^2 t=1): random paths -0.05866 +- 0.0011, impulse equation -0.05851; M^T N alone -0.135, so R removes 57% of it.

**For the average over a crowd: not without a further claim (D).** Each flow's propagator composes, G(t,s)=G(t,r)G(r,s); the average does not. C: crowd = one random uniform ride: every flow keeps the wave whole, <G(2)>=0.137 while <G(1)>^2=0.369 (k sigma = 1). Following the fluid removes a ride; that it removes the memory of the crowd's strain has no argument (G: it does not).
**Exact part that depends on the first meeting, Gaussian start only (D, Gaussian integration by parts):** <Phi[u] u_a u_b> = C_ab <Phi> + sum C C <d2Phi/du du>. First term: strangers. Second: the paths answer to what they carry, through the linearised flow with pressure over the whole interval. At any later meeting the field is not Gaussian and every cumulant enters. That is "never strangers", and it is the obstruction.

## Forms
**F1. Strangers carry: a local law in pairs of times, built to price the dependence.** Claim: the carrier is an independent copy with the same statistics. No constants. Vanishing in plain shear: nothing.
Written three ways: (a) velocity carried as dye then projected, (b) impulse (Weber), (c) vorticity (Cauchy). With carrier = carried all three give the same Navier-Stokes rate (C, 1e-16). With carrier a stranger (C, `start.py`, 9 and 13 independent waves, exact second time-derivative of wave energies from a Gaussian start; known answer: equal energies give zero, exact NS returns 1e-14):
| 9 waves, shell |k|^2=1, E'' | exact | (a) | (b),(c) |
|---|---|---|---|
| equal energies | 0 | 0 | +144 (total +288: energy made from nothing) |
| spectrum k^-4 | -36 | -54 | -36 (total +45) |
| one shell loud | -4752 | -7128 | -9360 (total +145) |
(a) keeps energy, is a real random process (positive energies, D), and hands over about **1.5 times** what the fluid does (1.46-1.50 across both sets for the first shell). So it fails "right at weak exchange". The claim written a second way does not survive: not unique. Limit: a uniform ride leaves single-time energies alone but two-time ones decohere.
**F2. The paths answer what they carry: two-time fields carried along paths (Lagrangian renormalised closure, Kaneda's LRA; L, from memory of its build, not run).** Repairs F1's broken assumption (independence) with no constant: correlation Q(t,t') and response G(t,t') of velocity measured following the fluid, each closed at lowest order by itself. Ride harmless, energy kept, weak exchange right by construction; literature Kolmogorov constant 1.72 with nothing fitted. No-viscosity and Gaussian-start limits regular. Weak points: it is prior art; it closes on pair averages, which this round asked growers not to redo; I know of no proof of positive energies; and which quantity is followed is a choice (Kraichnan's ALHDIA 1.77, L; the strain-based variant differs again, from memory). The second-writing trap applies to it too.
**F3. Cloud of origins, an integral over a neighbourhood.** Value at a point = average of earlier values over its cloud (exact for 2-D vorticity, D; viscous loss = variance over the cloud, Drivas-Eyink, L). Claim to close it: the cloud is Gaussian and independent of what it samples, spreading at d2X/dt2 = 2 int E(k) exp(-k^2 X/2) dk (Corrsin). No constants.
C (`frozen.py`, frozen 2-D random swirls, 2000 paths, two steps agree): one-component spread real/cloud at t=5: 9.1/11.4; 20: 29.5/54.6; 80: 68/227. Other random fields give 54-55 at t=80. **3 to 4 times too far, and growing.** Fluid on closed streamlines meets itself again for ever; the cloud treats each return as a stranger. The core's own case, and F3 fails it. It also fails a uniform ride if the ride in the cloud and in the field are taken independent (D).
**F4. The exact ledger (M,N,R) above.** Exact, local, survives zero viscosity (R=0) and plain shear. Not a closure: u itself must be known.

**Limits.** F4 and F1a: uniform ride harmless for single-time energies; no shear and plain shear need no special case. F4 holds at zero viscosity and uniform drift (D). Walls, zero stress and rotating frames: not examined for any form.

## Surprising prediction (of the core, not of a closure)
In a frozen 2-D swirl field transport does not settle to an eddy diffusivity: spread grows as about t^0.55 between t=40 and 80 (ratio 1.44-1.48; diffusion 2), where every eddy-viscosity or independent-carrier model says t^1. C, and already known as trapping (L): a surprise to the usual models, not to specialists. **I found no new one.**

## Reach
If a crowd rule existed: decaying and sheared homogeneous turbulence, rapid distortion (Cauchy exact there), passive scalars; walls through stopped paths (L, untested). The representation is three-dimensional from the start; in 2-D the stretching factor drops out.

## What would kill
F1: already fails weak exchange. F2: a negative energy at strong exchange, or two writings of its claim disagreeing beyond use. F3: already fails frozen flow. F4: an algebra error. **Core:** in resolved turbulence, pick pairs whose clouds of origin do not overlap; if their vorticity dependence is as large as for pairs that do, shared fluid is not the carrier (for velocity, pressure will make it large anyway).

## What is missing (why PARKED)
A rule for the crowd-averaged propagator following the fluid that is not a pair closure and puts in no time or rate. I have no way to get it: the average composes only for a memoryless crowd, and that brings in a crowd diffusivity, a clock. Also missing: a test bed with real material (small wave sets have none), and an equation for the overlap of clouds that is not itself two-particle dispersion.

## Tried and dropped: 7 forms
F1a (1.5x transfer), F1b and F1c (make energy from equipartition), F2 (kept only as the prior-art baseline), F3 (misses returns), F4 (exact, not a closure), F5 "the crowd forgets at once, following the pair" (dropped: ride example shows composition fails for a lasting crowd, and its diffusivity is a put-in clock). Not tried, dropped on reading: the seed's dP/dt = -(tearing rate) P and its hard/soft border (a rate and border put in). No form splits strong from weak, so there is no border to move. Not run for any form: losses 5,1,1; unstirred swirls; strong-partner nets; wider box.

## Questions for the archive
1. Has LRA, ALHDIA or another following-fluid closure been run on the version-10 lines, or ruled out as a pair closure?
2. Is there a judged statement on whether Galerkin nets may test material-based ideas?
3. Has the Weber mean-covariance split (R) been used here before?

## Sources (search summaries or part reads)
- https://arxiv.org/pdf/2608.16915 (abstract to Theorem 3.3 read as text; a preprint, unchecked beyond my check)
- https://arxiv.org/abs/math/0511067 (summary) - https://arxiv.org/abs/1606.00729v3 and https://arxiv.org/abs/1703.08133v2 (summary)
- https://ar5iv.arxiv.org/html/1909.05482 and https://arxiv.org/pdf/1011.2383 (search summary only; 1.72, 1.77)
- From memory: LRA's construction, Corrsin's hypothesis, Gaussian integration by parts, spontaneous stochasticity (Bernard-Gawedzki-Kupiainen).
Record searched for my numbers: only the files named in the packet. Version 6's impulse page (facts, not verdict) was read.
