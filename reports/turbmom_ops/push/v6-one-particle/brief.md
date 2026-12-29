# Version 6: one fluid particle and its chances (Ada's brief for Tyra, 29 December 2026)
Read [your standing and limits](../leads_v3_v4_common.md) first. You are in charge: this brief is where to start, not an order. Change it where you see reason, and write down why.

**The idea, in words.** Follow one particle of fluid and the chance that it has this velocity, at this place, with this velocity gradient (Lundgren, Monin, Pope: probability-density methods). Carrying, mixing by the particles' own motion and the work of shear are then exact and need no model. Momentum moves because particles carry it.

**Why a separate basket.** The hard part of version 2, swirls carrying swirls, is exact here. All that is unknown sits in two terms: the pressure's push on the particle, and the loss to viscosity, both *given what the particle is doing*.

**What is known against it. Start here**
- The usual models for those two terms are random walks with measured constants (Pope's C_0 and kin). They break our first rule. Nothing fitted means deriving the terms or finding what fixes them.
- Taken only to velocities, they amount to a stress model with a loss equation, and inherit its faults in jets (`ideas/scout_2026-12-12b.md`).
- The chance of a velocity at one time doesn't show how fast it is forgotten: any noise strength fits with its own drift (`judge/round_4_proofs_derivation.md`). A time has to come from more than one point, one time or one velocity.
- The exact chain (Lundgren): one point needs two, two need three. Where to stop is a choice.

**Record to start from** (from `reports/turbmom_ops/`): the three pages above; `ideas/round_4/evander/card.md`, `ideas/round_4/ignatius/card.md`, `ideas/round_4/mathilde/card.md`; `prior_art_reports/first_principles_handover.md` (Van Slooten & Pope 1997: rapid distortion exact in this frame). To read first: Lundgren 1967; Pope's review of these methods; tetrads (Chertkov, Pumir & Shraiman 1999); velocity-gradient models that need no constant, if there are any.

**First question.** Which exact demands (uniform ride, no divergence, energy balance, rapid shear, stillness at a wall) bear on the two unknown terms, and do they, with gradient or a few particles added, leave anything free?
**First steps.** (1) Record and papers, one page. (2) On paper: the exact equation, the two unknowns, each demand and what it fixes; count what stays free. (3) One candidate with every choice listed, or a plain no. (4) Lines, pushed, then the smallest test that could stop it.
**Stop:** what is left free after the demands is a number or a function, and more particles don't remove it.
