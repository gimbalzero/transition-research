SEEDER REPORT  source=impurity and embedding methods (Sigvor)

The equations below are my own translation to the Navier-Stokes equations. None comes from the papers, and none has been derived through.

## Seed 1. The reply through the other (dynamical cavity)

**Core.** What an eddy gets from its strong partner is partly its own earlier push, returned. Two eddies that have met are dependent through each one's recorded answer to the other. Only "the partner as it would be had I never existed" is independent of me.

**Everyday picture.** A friend who has started using your phrases. Agreement from them is partly your own voice.

**Carried between meetings.** A two-time answer kernel for each pair: a push by a at time s gives this change in b at time t.

**Ends the memory.** The answer fades as b is deformed by the mean strain and by others, and as viscosity acts. No time is put in.

**Crowd and pair.** The crowd supplies an almost random forcing and blunts b's answer. The pair gives the crowd back the same kind of forcing and blunting. Since every eddy is someone's crowd, the two must agree.

**First equation.** Take b = b_cav + db, with db(t) = -∫ G_b(t,s) P[(a·∇)b_cav + (b_cav·∇)a](s) ds. Then feed -P[(a·∇)db + (db·∇)a] into a's equation. a now has a memory term (forward coupling × G_b × backward coupling) and a noise term (coupling² × the correlation of b_cav). These are separate objects, and no equality between them is available away from equilibrium.

**Strong and weak.** No border: one formula for all partners. "About one strong" should come out as a computed participation number, (Σ|Γ_b|)² / Σ|Γ_b|², where Γ_b is b's share of the memory term. Summing the weak ones statistically is a convenience, and moving that split by two must change nothing.

**Frame and box.** Write it following the pair's centre, so uniform sweeping drops out and only differences of velocity couple. Distant partners enter through pressure, inside P.

**Where the picture breaks.** The cavity method's exactness rests on sparse, tree-like networks, where two branches share no one. Eddies overlap, and removing one leaves a hole in an incompressible fluid, so "without me" has to be defined as a field.

## Seed 2. The shadow (embedding with a bath the size of the fragment)

**Core.** However large the surroundings, the part of them that depends on an eddy has no more degrees of freedom than the eddy itself. There is one "shadow" of the same size, and everything else is a core that knows nothing of it. The strong partner is this shadow, which is not any eddy one could point to.

**Everyday picture.** A hand and its glove, in a warehouse full of other cloth.

**Carried between meetings.** A whole flow field, the shadow, with its correlation strengths to the eddy. "Having met" means these strengths are not yet zero.

**Ends the memory.** Correlation drains from the shadow into the core through stretching, breaking and viscosity, and the shadow itself changes identity.

**Crowd and pair.** The eddy and its shadow are solved in full, and the rest acts on them as noise and damping. The self-consistency demand: cut the fluid anywhere, at any size, and the embedded pair must give the same second-order statistics as its neighbours' embeddings give for the overlap. That demand, not a constant, is meant to set the noise and damping.

**First equation.** With C the velocity-difference covariance between the eddy (e) and the rest (r), take the singular value decomposition C_ee^(-1/2) C_er C_rr^(-1/2) = U S V†. The columns of V with nonzero S are the shadow. C evolves by ∂C/∂t = L C + C L† + Q, with Q coming from the nonlinear terms of the rest.

**Strong and weak.** The spectrum S orders the partners and no border is needed. If it has one dominant value, that is the "about one strong". If it does not, the picture says several.

**Frame and box.** Built from velocity differences. The shadow is set by correlations that decay, so a larger box only adds core.

**Where the picture breaks.** The bound on the shadow's size is exact for linear correlations (Gaussian variables), or for a quantum state split in two. A turbulent field is not Gaussian, and dependence in its triple products need not fit in the shadow. The quantum versions also have a variational or reference state behind them, and a fluid has none.

## Seed 3. Swapped material (the memory is in the fluid, not in a coefficient)

**Core.** When two eddies meet, they exchange and co-stretch fluid. Each leaves carrying material whose vorticity was set partly by the other. At the next meeting they are dependent exactly as far as that material is still inside them and not yet smeared out.

**Everyday picture.** Two dancers who swap ribbons while dancing. The ribbons keep twisting, and in time they fray into the general colour of the floor.

**Carried between meetings.** For each fluid element now in eddy a, where it was at the last meeting and how it has been deformed since. In inviscid flow the vorticity follows exactly, ω(t) = F ω₀, with F the deformation gradient.

**Ends the memory.** Stretching thins the swapped filaments until viscosity diffuses them into their neighbours. Stretching and ν together fix the lifetime, with no time put in.

**Crowd and pair.** The crowd deforms F and so hides the shared material without destroying it. Only viscosity destroys it. The pair hands the crowd its frayed material, which is how today's strong partner becomes part of tomorrow's weak ones.

**First equation.** An exchange density M_ab(x,t) = the probability that the fluid at x now, counted in eddy a, was in eddy b at an earlier time, with viscosity written as random paths. It obeys an advection-diffusion equation in the two times. The dependence of a on b is the Cauchy formula averaged over M_ab.

**Strong and weak.** The strong partner is the one with the largest share of swapped material. This is a continuous number with no border.

**Frame and box.** Material identity is the same for every observer, and a uniform sweep moves both ribbons alike.

**Where the picture breaks.** Ring kinetic theory and embedding methods carry statistics of states, not labelled matter, so this seed leaves the source at this point. Pressure also makes eddies depend on each other with no material exchanged, and the ribbons do not record that.

## What a second reading changed
- **Reciprocal cavity paper.** The first pass said the neighbour's law stays conditional on the receiving node's whole history. The second showed that in the linear case this separates into a delayed self-reaction, proportional to the product of the two couplings, and a separate noise term proportional to the coupling squared. Seed 1 is built on that separation.
- **Liquid DMFT paper.** The first pass suggested a ready-made "pair in a bath". The second showed that the pair's starting condition is taken from equilibrium statistics, and I saw no treatment of flow or shear in the portion covered. What the pair "already knows" is supplied from outside there, and eddies have no such supply.
- **Diagrammatic DMFT review.** The second portion showed that one-channel ladders break sum rules and are repaired by a shift fixed by the sum rule (the λ correction). Agreement at one-body level therefore does not give agreement for pairs, which is why seed 2 demands agreement on overlaps.

## Sources
All were read **in part**, through a fetch tool that returns a small model's summary of the page rather than the text itself. None was read in full, and I quote none of them.
- [Agoritsas, Maimbourg, Zamponi, liquid DMFT](https://ar5iv.labs.arxiv.org/html/1808.00236): about the first 200,000 of 261,000 characters.
- [Rohringer et al., diagrammatic extensions of DMFT](https://ar5iv.labs.arxiv.org/html/1705.00024): about the first 200,000 of 317,000 characters.
- [Metz and Pérez Castillo, cavity method with reciprocal links](https://arxiv.org/html/2606.08689): about the whole length in two passes, with parts reported as cut off.
- [Wouters et al., density matrix embedding](https://ar5iv.labs.arxiv.org/html/1605.05547): one pass.
- [Kinetic theory review with ring collisions, cond-mat/9707146](https://ar5iv.labs.arxiv.org/html/cond-mat/9707146): one pass. It says recollisions, where a pair meets again through a third body, break the assumption of uncorrelated pairs.
- [Active-particle diffusion and collisional memory](https://arxiv.org/html/2601.13274v1): one pass. Its memory time is measured from simulation, not closed.
- Search summaries only, not used in the seeds: [Manacorda et al.](https://arxiv.org/pdf/2002.09216), [Tarabolo and Dall'Asta](https://arxiv.org/html/2406.14200v3).
- From memory: the Schmidt bound restated as canonical correlations of Gaussian variables, the Cauchy vorticity formula and its random-path form with viscosity.
