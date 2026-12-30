LIBRARIAN REPORT  commit=67b7ce01c94b00e74e6407124f2b0fb1c01c4984
Hallgerd. R = /home/user/transition-research/reports/turbmom_ops. D = R/../turbmom_derivations.md.

**CENSUS**

1. **Complete root list against time averages:** not found outside this round. The round's own KS and Lorenz numbers are screen-grade (census.md).
- Nearest: R/ideas/round_4/konrad/check.log.txt, unjudged. On the map x->x/a, (x-a)/(1-a) the exact mean is 0.5. Single solutions give 0, 1 and 0.247. Instability-weighted orbits up to length 8 give 0.503; equal weights give 0.301. These are periodic orbits of a map, not steady states of a truncation.
- Judged (R/judge/round_4_proofs_derivation.md §C): every raw steady identity holds for laminar flow and for all mixtures. Konrad's "no finite set can give the mean flow" may not be cited.
- Published, per our record only: R/push/v4-mean-and-swirls/round/prior_art/census.md (Chandler & Kerswell 2013; Golden 2026).
- Terms: homotopy, total degree, all roots, every equilibrium, census, Kuramoto, Sivashinsky, Lorenz, random starts, invariant solution, periodic orbit.

2. **Different wave speeds:** nearest is R/ideas/round_4/konrad/reply.md §2 (unjudged).
- It treats stacked copies in uniform shear: "copies at different heights ride at different speeds". Dense copies can't be steady; sparse ones leave the spacing free. It also notes that between walls each size is one wave with one speed.
- Judge (R/judge/round_4_exclusions_derivation.md A4): dense stacks without rotation etc. can't live; with spanwise rotation that is false. At finite spacing "copies pass each other, the state isn't steady". Large waves spanning the gap exist.
- This differs from your question: copies stacked in height, with no count of roots in a wide box.
- Published remark: Sekimoto & Jiménez §2.3 (R/prior_art_reports/round_4_exclusions_after.md).

**Counting continuous families:** not found. round/chosen.md lists it as open. The census prior art says generic finiteness does not cover symmetric channels and boxes as stated.
- Terms: wave speed, different speeds, two travelling, continuous family, stacked copies, shear-periodic, snaking, Kac-Rice.

3. **Onset numbers:**
- **2040 (pipe):** R/ideas/round_2/deductible_prior_art.md, line 67: "Above 2040, splitting outweighs decay". This is Avila et al. 2011 as stated in Barkley et al. 2015; the primary was not read.
- **128, 325, 773:** not found (terms: these numbers, 127.7, Nagata, Waleffe, Tillmark, Daviaud, Avila, onset).

**STAMP**

1 and my question 11. **Dye against velocity at Pr = 1, and turbulent Prandtl number by height:** none found for any wall flow, so I have no value with a height and a source.
- **Model setting, not a measurement:** Pr_t = 0.90 (R/b1d/SPEC.md line 177; R/b1d/solver_equations.md line 69). Molecular Pr is 0.72 (channel) and 0.71 (pipe).
- **Pipe:** /home/user/transition-research/data/pipe_dns/README_source.txt, lines 124-174: Pirozzoli runs D, E, F (Re_tau about 1970, 3030, 6010) carry a Pr = 1 passive scalar. The scalar quantities it lists are in flowprop_2025.dat, which I did not find in our data folder. The committed profile files have 8 columns, none scalar.
- **Compressible DNS** (data/compressible_dns, cold walls, M 1.5 and 3): the channel files have T/T_w, uv+ and a column "uT+"; the README does not say which velocity component it is. The pipe files have T/T_w and no heat-flux column.
  - These files are references for scored supersonic rows. I read the READMEs and column headers only. Getting more from them is the coordinator's decision.
- **Citations only, no values held:** R/survey_1d_benchmark_2026-12-21.md line 93 (Kasagi 1992; Kawamura 1998/99; Abe 2004; Alcántara-Ávila 2018 [verify]; Pirozzoli et al. 2016; Kader 1981).
- The card's "0.85 to 0.9" and "lower farther out" are its own memory; I found neither in the record.

2. **Constantin-Iyer and loops:** I found no mention of the laminar scatter problem and no closure of the route statistics.
- **Ignatius** (R/ideas/round_4/ignatius/card.md, Form 2A, unjudged): U(y) = F·T(y) - <integral of dp/dx along the path>, with T the mean time since the wall. Parked: "exact, but it adds unknowns"; missing is how fast v moves the paths. It treats the mean only, not scatter.
- **Sibylla** (R/ideas/round_4/sibylla/card.md, Form 2b): T(y) = integral of K(y,y')U(y') dy'. K is non-negative for x-uniform motion. Lifetime and spacing are missing, and pressure breaks the rule for motion that varies along x. Her loops are carriers of vorticity, not a circulation stamp.
- **Published, per round/prior_art/stamp.md:** in Eyink-Gupta-Zaki the mean Cauchy invariant is conserved while its variance grows exponentially.

3. **Winding-loop circulation stamp with walls:** not found, tried or excluded.
- Nearest: R/ideas/v2_ten_ideas.md idea 1 (paper, not judged). It mixes absolute vorticity with short memory. A log law needs s = 1, and then the stress is zero at R = -1. That is a mean-field transport of vorticity, not a loop stamp.
- Terms: loop circulation, circulation stamp, winding loop, loop equation, Migdal, Kelvin, Constantin.

**EDGE**

1. **D78 damping:** yes, strain form (D, lines 11233-11237 and 11411).
- L_ev0: stress 2(nu+nu_t)s_ij with nu_t frozen; in the log layer nu_t = kappa u_tau y, nu -> 0. L_ev1 adds 2 nu_t s_xy to the xy and yx components.
- Disturbances: all divergence-free 3-D Fourier fields (alpha, beta); v = 0 at the wall and u = 0 at the top only. The optimum is a streamwise-uniform streak at every scale.
- kappa = 0.624 (ev0), 0.564 (ev1). Judged SOUND WITH LIMITS.
- **Multipliers or stress of the marginal modes:** not found in validation/turbmom_d78_*.py or D (terms: uv, stress, multiplier, population, superposition).

2. **Laminar profile projected onto the energy-stable set:** not found in our record (terms: stable set, projection, closest to laminar, convex set, Lagrange multiplier, background, Howard, Busse, Malkus, Doering).
- Nearest recorded: round/prior_art/edge.md, energy and background bounds (Busse; Doering & Constantin; Plasting & Kerswell 2003): a whole optimal profile as a ceiling, with drag constant in Re. Also Malkus 1956 and Reynolds & Tiederman 1967.
- I did no web search, so whether it is published is unchecked.

3. **D83 E83.5 and pressure:** yes, within its own formulation (D, lines 14073-14093).
- The pressure-like q term forces: Lambda u divergence-free for every divergence-free u.
- Constant diagonal weights must be equal once oblique waves exist. Symmetric S is sI for two generic directions, and sI + t n n^T for one. Single-direction classes admit unequal weights.
- Judge (R/judge/D83_derivation_rev1.md, SOUND WITH LIMITS): exact only given static constant multipliers and a feedback f whose gradient part is left free, not "no assumption". Derivative-weighted forms were not examined.
- validation/turbmom_d83_robust.log: HOLDS; 0.6243 and 0.5643.
- Difference from the card: D83 certifies a linear eddy-viscosity operator with an unknown feedback in the log layer, not the nonlinear energy v·Mv/2 in a region about a point.

4. **Konrad's ladder:** no tile or flow was solved.
- Only made-up checks (check.py; check_reply.py).
- R/ideas/round_4/README.md, decision 2: the one-tile solve (4 to 23 core hours) is not run.
- His reply: the ladder "can't be mended inside its core as worded", and rule 8 is withdrawn.

**12. Has an idea concluded that a mean-flow condition needs a statement of how other swirls damp a test swirl?** Places that say this or something close:
- **Most direct, judged:** R/judge/round_4_exclusions_derivation.md §B finding 1 (Evander): "What must be neutral is mean flow plus the smaller swirls' drag, L[U] + C, not the mean flow alone", within a steady closure that is linear and homogeneous in the swirls.
- **edge.md §3 and §10:** for any size-local edge using molecular nu alone. A dimensional argument, not a proof; unjudged.
- **D78:** assumption A78.1 (D line 11379; R/discriminator/assumptions.md #103, OPEN). D §8, lines 11517-19: a damping from smaller eddies only would, on paper, need a chosen cut-off.
- **Related, about the slope:** multiplying swirl-on-swirl by c must give kappa/c (theory_book/README.md §2, JUDGED). From this, R/push/other-foundations/page.md says an optimum can choose only if its laws contain that strength.
- **Osric** (theory_book/lab_book.md, near line 273; HINT, unjudged): without wiping, the slope goes back to a neutral mean; with wiping, the rate is like-sized swirls acting on each other.
- **Seeds, untested:** round/seeds/thorgerd.md; R/ideas/round_3/like_size_group.md item 2.
- Terms: test swirl, other swirls, swirl on swirl, drain, disturbance viscosity, damps, neutral.

**Not searched**
- Other branches (including versions 2, 3 and 5-9 work not on this one), git history, R/b1d/versions.md, and the web.
- R/prior_art.md and R/../turbmom_results got pattern searches only.
- No closed file was opened. Two broad searches were refused by the hook because they reached score files; I narrowed them. One search also showed a line from a judge audit about scored rows, which is left out here.
- No files were written.
