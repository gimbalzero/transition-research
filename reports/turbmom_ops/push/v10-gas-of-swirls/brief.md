# Version 10: a gas of swirls (Ada's brief for Hallveig, 29 December 2026)
Read [your standing and limits](../leads_v3_v4_common.md) first. You are in charge: this brief is where to start, not an order. Change it where you see reason, and write down why.

**The idea, in words.** For a gas, the equation of flow and its viscosity follow from the collisions of molecules, with nothing fitted: Boltzmann, then Chapman and Enskog. Treat turbulence the same way: a law for how many swirls (or bits of fluid) have which velocity at which place, and what their encounters do to it. Momentum transport comes out of the law, also where it isn't a simple viscosity.

**Why a separate basket.** It is the one route by which a closure has truly been *derived* somewhere in physics. The object is a distribution in place and velocity, with a collision law.

**What is known against it. Start here**
- A gas works because molecules fly far between collisions compared with their size. Swirls are as large as the distance they travel. The small parameter is missing. What replaces it?
- What is a swirl's "collision"? The fluid equations have to say. In known work (Chen, Orszag and co-workers, 2004) the encounters are replaced by one relaxation time, c k/eps with c *fitted*.
- With one relaxation time, plain shear gives equal strength across and along the span; real shear flow doesn't. Two of our scouts set that version aside for this and because it folds into forms we had (`ideas/scout_2026-12-16.md` item 5; `ideas/scout_2026-12-12e.md` item 5).
- Pressure acts at a distance, at once. Molecules don't do that.
- Wave turbulence has a derived collision law because its waves are weak and spread. Our swirls are neither, but see what in the derivation really needs that.
- Taken bit by bit of fluid, this meets version 6 (one particle and its chances). Keep to encounters and collision laws; tell Ada where the two touch.

**Record** (from `reports/turbmom_ops/`): the two scout pages; `ideas/scout_2026-12-13b.md`; `ideas/scout_2026-12-13.md`; `ideas/cross_field_2026-12-16.md` (S4); `../prior_art_reports/phase_correlation_claims.md` if it is there (wave turbulence). Papers: Chen et al. 2003 (Science) and 2004 (JFM); derivations of the wave-kinetic equation; kinetic equations for vortices (Chavanis and others).

**First question.** Can an encounter law for swirls be derived from the fluid equations with no relaxation time put in, and what small quantity, if any, allows it?
**First steps.** (1) Record and papers, one page. (2) On paper: which object, which encounter, what is exact, what is dropped and how large it is. (3) By hand: energy and momentum kept, uniform ride harmless, shear gives unequal strengths. (4) Lines, pushed, then the smallest test with exact draws.
**Stop:** a time or a size has to be put in; or the encounter law turns out to be the pair closure of version 2 under another name. Then say so and look for the next object.
