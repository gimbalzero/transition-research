JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation.md  commit=00ad6b43e2d5
VERDICT: UNSOUND as a derivation ready to freeze. It is usable as a labelled, unsolved candidate.
Reason: steps 1-3 are standard and essentially exact, but step 4 is several assumptions rather than one, its operator is not fully defined, c is matched rather than derived, and the memory test shows less than the page says.

RULINGS
1. Exact labels: SOUND, with conditions the page omits.
2. "One assumption", c, operator: UNSOUND as stated.
3. Scripts: spin SOUND with limits. Memory: the sign result is SOUND for its narrow setting; the fading numbers and the comparison with the older form are UNSOUND.
4. Missing list: incomplete (UNSOUND as a complete list). Survival of the candidate on paper: OPEN.
5. Claims: see the end.

FINDINGS (line = v2_equation.md)

1. [decides] Step 4 contains at least five separate choices (l.12-15).
 - The fourth cumulant acts as linear damping of the same triad, added leg by leg.
 - The rate is equal for all components and directions, and spin and shear do not alter it.
 - The local dissipation e(y) stands for the energy passing through every size at that height. The words say "energy passing down through their size"; the operator says dissipation. These differ for the largest swirls, the viscous range and wherever energy is carried across y.
 - The operator is this one among several (admitted, l.34).
 - Boundary conditions on H (finding 2).
 So the operator does not follow from the words.

2. [decides] Two readers would build different equations. The page never states:
 - the wall condition on H. The script uses "free" for u,w and zero for v, disclosed only in code (`HN`, `HD`);
 - that H must be projected back onto divergence-free fields. With e varying in y, H does not commute with the divergence. The script projects;
 - whether H acts on vector components or as a vector Laplacian in curved coordinates. So "curvature needs no extra term" holds for L but is undefined for H.
 The "no extra term" claim for spin and shear is exact for L in steps 2-3. For the fourth cumulant it is part of the assumption.

3. [decides] c is matched, not derived (l.16). fp28 chose lam = 0.4918 so that a different closure returns the LRA value Ko = 1.72. goal.md allows a published-theory number only as "chosen", "never derived", and only after three conditions; the page shows none of them met. goal.md also says the assumption "carries no number"; this one does. No flow data enter c, so "not fitted to flow data" is true.

4. [decides] An exact wall limit is violated. The nonlinear source of wall-normal vorticity vanishes like y^2 at a no-slip wall (hand derivation), so the true fourth-cumulant term does too on that leg. H does not.
 - My check (uniform e, k=1, f = sin(pi y/2)): free condition gives Hf(0) = -1.10 / -1.13 on two grids, where f = 0.
 - Zero condition gives Hf = 1.33 y, still not y^2.
 The y^3 law for the shear stress (R7) can survive, given no-slip and projection. The size of the error in the wall layer is unknown. Not on the missing list.

5. [decides, for the evidence row] The "older evidence" (l.30) comes from a different equation. EDQNM_SHEAR_FREEZE.md, C2: "The mean shear is left out of the third-moment relaxation." That is exactly the term step 3 claims to keep. The page discloses only the different rate. The numbers (-4%, -14%, 76%) are quoted correctly, but do not support this candidate.

6. [limits] "Slowest fading -0.09 to -0.20" is set by the height of the test box. It equals the local rate at the lid, -c e(top)^(1/3):

 | slope const. (90 deg) | L=5 found / lid | L=7 found / lid |
 |---|---|---|
 | 0.2 | -0.183 / -0.181 | -0.093 / -0.093 |
 | 0.4 | -0.145 / -0.143 | -0.074 / -0.074 |
 | 2.0 | -0.085 / -0.084 | -0.043 / -0.043 |

 In an unbounded layer it tends to zero: memory fades, with no minimum rate.

7. [limits] The committed code breaks on a taller range. At L=7 it reports growth, +0.09 to +0.40, rising with the grid. I traced this to rounding in the cube root: with a root taken from singular values every case fades again. So the "holds" survives, down to slope constant 0.05, but the script cannot be used for other ranges as it stands.

8. [limits] The memory test does not discriminate. Placing e outside the root also passes with nearly the same numbers. It supports no particular form of H.

9. [limits] "The older wall form grew here" is wrong. LRA-T 9.10 was another operator (L+G7) on another test, and left open whether the growth was a grid effect.

10. [limits] "No swirl grows even briefly" at 0.4 and up is confirmed in the energy norm: the instantaneous rate is negative (-0.076 at worst for 0.4). At 0.2 I get 1.40, as logged. It covers one leg, no viscosity, free slip and an assumed log profile only.

11. [limits] Negative energies need neither waves nor shear. Step 3 keeps dC/dt; the usual positivity argument needs the Markov form. In my toy network (one mode in 50 conserving triads, no wall, spin or shear) the minimum energy is -0.72 when transfer is four times the memory rate squared, and stays positive at ratios of 1 and below; the Markov form stays positive throughout. A steady state is not affected by this route. Item 1 of the list names only waves or shear.

12. [limits] The spin script is right for what it computes.
 - I re-derived the drift, the angle signs and the average atan(x)/x: correct for a round, mirror-symmetric state.
 - The corrected factor of two is right: an independent single-integral flux formula gives 1.00998, the same number.
 - The remaining 1% is not grid error. It means c = 0.559 does not return exactly 1.722; flux 1 needs about 0.564.
 - Demand (b) is a code check, since c was matched to this flux.
 - The rate uses e of the unspun state. With e as the energy actually passed down, 0.789 / 0.276 / 0.049 become 0.823 / 0.286 / 0.049.
 - Holding the spectrum fixed is disclosed.

13. [minor] Energy conservation by T is exact only if C stays divergence-free on every leg with no flow through the wall. That needs the projection of finding 2. The page admits it was not run.

14. [minor] Step 2's "no slip" does not cover the free surface of the open channel listed in step 1. Spin about axes other than the spanwise one needs a second mean-flow equation.

15. [minor] "Demands written before the run" cannot be verified: scripts, logs and page entered in one commit.

MISSING FROM THE LIST (each could kill or badly wound it on paper)
 a. The wall limit of finding 4, and the wall condition and projection of H.
 b. Small swirls in weak shear. v2_round_pieces.md already holds measured values (A1, A2) and shows the full LRA theory missing A2 badly. This candidate's own values follow from its equations without a flow solve and are not given.
 c. Flow without a downward energy passage. In exactly two-dimensional motion, or as fast spin drives e to 0, H goes to 0 and step 3 becomes the undamped quasi-normal closure, on record as giving negative energies (DERIV_CHANNEL_CLOSURE C1).
 d. Weak turbulence. H scales as energy^(1/3), while the exact correction is analytic in the energy. The laminar limit holds, the approach to it does not.
 e. The status of c under goal.md.
Order: the definition of H (item 2 plus a) must come before item 1, since positivity cannot be tested on an undefined operator. b is cheaper than items 3-5. Cost (item 6) decides whether this is a usable 1-D equation at all, and is placed too low.

MAY BE CLAIMED
 - A candidate closure is written down: exact second- and third-moment equations plus an assumed damping. No fit to flow data. Unsolved.
 - In a round state with fixed spectrum, spin reduces the energy passed down, as 1/W when fast, with no spin coefficient.
 - In the inviscid constant-stress test the single-leg memory operator has no growing mode, for slope constants 0.2 to 2.

MAY NOT BE CLAIMED
 - "One assumption", "c isn't fitted: it follows", "nothing chosen", first-principles, or derived.
 - A definite rate of memory fading, or that this wall form is better than the older one.
 - Support from the December shear run, or anything about the log law, wall layer, stresses, positivity, or any flow or speed.

RAN: verify_logs on both scripts (both OK); own checks t1-t8 in this directory, each under five minutes.
NOT CHECKED: the LRA derivation of 1.722; positivity with shear or next to a wall; the viscous layer; the effect of different H forms on stress; my zero-condition memory run was inconclusive (undamped boundary points); literature. An uncommitted positive-energy script and page edit appeared in the worktree while I worked; they are not part of this commit and were not judged.
