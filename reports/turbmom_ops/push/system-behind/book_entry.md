## 12-27, is there a made-up system behind the next form? (Hildburg)
**Question.** Kraichnan's direct interaction is obeyed exactly by many copies with random couplings, so its averages are possible. Is there such a system for equations (3) to (8), read on paths, and does it choose among the ways of putting full answers in?

**Reasoning.** *At places.* du^a/dt = L u^a + sum phi_abc b(u^b,u^c); zero energy per trio makes phi symmetric. Carry copy b at its own speed V^b. With (x o y)_a = sum phi_abc x_b y_c, this is harmless only if

    (V o x) o y = V o (x o y) = x o (V o y)

Symmetric and associative: all matrices phi_.b. commute, one turn of the copies makes them diagonal, and the copies are separate fluids.
*On paths.* Put the couplings into the gradient at the moved place:

    d xi^a/dt = u^a + A xi^a,    d u^a/dt = -A u^a - D_i^ac lam^c + nu (D_j D_j)^ac u^c,    D_i^ac u_i^c = 0
    D_i^ac = delta_ac d_i + N^(-1/2) sum_b phi_abc [ (div xi^b) d_i - (d_i xi_l^b) d_l ]

D is antisymmetric, so pressure does no work; only gradients of xi enter, so carrying drops out; xi = 0 leaves linear motion whole. A new labelling needs D_i D_j = D_j D_i, which again asks for commuting couplings.

**Outcome.** *HINT, one hand.* A system exists with paths labelled once, at the start. It agrees with (3) to (8) at second order (miss 1e-11 to 7e-6, six cases with shear and viscosity). Energy balances to step error with four copies. Averages are possible, and bounded at finite time as in the fluid. But it has no averages by size at later places, and no such system stands behind labelling at each nudge, so it chooses none of the listed forms. C = G R becomes an equation of its own. In one random uniform gradient held in time every listed choice misses the exact fourth order (.0088 against .0243 without viscosity), and dividing by the full answer blows up. Equal sharing, small fast partners, two dimensions and composition in time choose nothing either.
**Broke on.** "One system can mix copies, ignore carrying and be labelled at any time." Two of the three can be had.
**Taught.**
- Write "harmless" as a condition on the couplings before searching for a system. Three lines of algebra closed the road at places.
- The usual obstacle, carrying, isn't the last one. On paths it goes away, and labelling takes its place.
- (3)'s loss knows when the nudge came. No single linear Langevin equation does, so one noise can't make (3) possible for all nudges.
- A demand under which B_w = 0 can't separate the choices, since they differ only in S and Z.
- Before copying files by a pattern, count them and look at the free space. Mine filled the shared disk for about a minute.

**Unsure.** The many-copy equations on paths aren't written out in components or solved. In 3-D a second random coupling is free. Whether starting anew at each nudge can hand back averages at places without a chosen age. Couplings that differ by trio aren't excluded, but need a rule for how randomness fades with size.
**Files.** `page.md`, `programs/`.
