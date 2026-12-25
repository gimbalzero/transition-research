# Piece 4, rough walls: first page

> **Ruled on in part, 2026-12-25** ([report](../../judge/rough_shape_proposal_gate.md)): a shape is an admissible, drag-free input, with gated shape files. Proof A holds with limits, proof B only as a statement about *all* surfaces. **Corrected after it:** the table of section 1,
> two sentences of section 2, and the claim that four rows are "the best posed of all". Not ruled on: sections 3 to 5 and 7.

Flora, 2026-12-25. Paper only, unjudged. No flow solved, no score opened, nothing compared with a target. **Seen, so declared:** the two rough-channel centres, which `b1d/SPEC.md` section 12 prints, and
the five pipe friction values, which follow from two listed parameters (section 6). They are used nowhere below.

**The problem in one sentence.** *Given the shape of the solid surface, the fluid and the driving force, and no measured drag of any wall, find how far the mean velocity above the surface lies below that over a
smooth wall at the same wall stress.*

## 1. What the 13 rows really give
| Rows | Given as input | What that is | Well posed without a measured drag? |
|---|---|---|---|
| 5 pipes (sand) | grain size over radius, Re, "uniform sand grains" | **a geometry, not complete:** size yes, spacing and shape no | **yes, once the grain layer is stated.** 8.5 is not an input here; it would be an *output* |
| 2 channels (G24) | Re_tau, k/H, k_s = 1.05 k | k_s is the source's fit to the drag of **this same surface**, in the same series of runs | **not as given:** the answer goes in with k_s. Yes, from the shape |
| 2 grit, 2 graphite | Re_tau, k_s | k_s from the drag of the same surface at higher k+ | **not shown.** k_s is measured drag of the same surface, so a pass with it doesn't count under our goal; whether k_s could decide these rows is open. From the shape: yes, once the grit map is confirmed |
| 2 Barros | Re_tau, k_s | the same; Re_tau also rests on a half-height taken from the facility's description | **not shown**, as above; the published shape has gaps |

**Is the shape published?** Looked up for this page by a source finder; "opened" means the file or paper was read, geometry only.
| Rows | Shape | Missing |
|---|---|---|
| 2 grit, 2 graphite | **yes.** Height maps of the simulated surfaces, 1000 x 500 points, openly licensed (CC BY 4.0), [10.5525/gla.researchdata.356](https://doi.org/10.5525/gla.researchdata.356), opened; their height statistics agree with the paper's table | for the grit rows (Thakkar et al. 2018): that its map is the same one, and how it is scaled and tiled at k+ 15 (half size, 2 x 2) |
| 2 channels (G24) | **as a recipe:** Gaussian heights, spectrum slope -2, cut-offs 0.8 H and 0.08 H, k_rms 0.02 H, clipped ([arXiv:2106.08160](https://arxiv.org/abs/2106.08160)) | the map itself. A statistical twin can be made; whether the spectrum is meant per wave or per ring is not stated |
| 2 Barros | **in part:** Gaussian, spectrum slope, k_rms, mean slope | both cut-offs, and whether the slope is that of the filter or of the spectrum (a factor 2 in the exponent). The mean slope can replace one cut-off; one stays free |
| 5 pipes (sand) | **in words:** sieved building sand, mean size from several hundred grains, held in lacquer, mean projection equal to the grain size on a test plate, voids between grains ([TM 1292](https://ntrs.nasa.gov/citations/19930093938), sections I.2 and I.4) | grain shape, packing density, depth of embedding |

So the **graphite** rows have a complete published shape, and the **grit** rows too if the deposited map is the one that was simulated.

**Where I disagree with the brief and with goal.md.** They say 13 rows need the measured 8.5. For the five sand rows k is a sieve size, so nothing measured in a flow goes in. For the other eight, 8.5 is only the
unit in which k_s is quoted. The measured thing is **k_s itself, one number per surface**. Deriving 8.5 would not free those eight rows. Only their shapes would.

## 2. Two proofs
**A. A rule whose only roughness input is the number k_s must contain a measured constant or compute one reference wall from its shape.**
k_s is defined by "log law with intercept B, B = 8.5, kappa = 0.4". Quote the same walls with another B and every k_s changes by the factor exp(0.4 (B - 8.5)), while no flow changes. A rule that sees only the number k_s
gives another answer unless it knows B. It knows B by importing it, or by computing the wall that B was read from, sand, from its grains. (Judge: a theory could also supply B; and one computed sand wall replaces 8.5 only if it returns the line the sources used, and their lines differ.)

*What this opens:* "k_s" can be read as "the size of sand with the same drag". One calculation of one sand layer then replaces 8.5 for every fully rough row quoted in k_s. R9 (no measured turbulence quantity as input)
is still broken by k_s.

**B. No single function of k_s+ is right for all surfaces in the transition.**
When k+ goes to 0 the flow around the elements is Stokes flow. The turbulence above feels only two lengths: the depth at which the mean shear seems to vanish, l_x, and the same for cross-flow, l_z. If they are equal, the
wall is a smooth wall moved down, and the roughness function is zero. So it is c (l_z - l_x)+ to first order, c a number of the smooth wall. Take one blunt, elongated element, once laid along the flow and once across. l_z - l_x has opposite
signs. Scale the two walls to the same k_s. Same k_s, same small k_s+, opposite roughness functions. **So no function of k_s+ is right for all surfaces.**
*Rests on:* c is not zero (known: about 0.66 to 1, [prior art](../../prior_art_reports/rough_height_spectrum_before.md)), and both walls have a fully rough limit, so the elements must be blunt and of finite length: long ridges along the flow have none. The archive has the same thing measured: sand's fit and one cube surface about 1.0 apart at k_s+ 14.

**What B doesn't reach (judge).** The six transitional rows. Their surfaces have no strong preferred direction, so l_x = l_z and the leading term vanishes ([same result here](spectrum_viscous.md)); they sit at k_s+ 5 to 53, not near zero; and no two of them share an input. My first version said a k_s rule could pass them
"by luck, never by being right". That was not proved and is withdrawn. What keeps k_s out is the goal: it is measured drag of the same surface. B also needs k/H to go to 0 and spacing that shrinks with height.

## 3. What is exactly known
Omega is the fluid region, G the driving force per volume, brackets the time average, all walls at rest.
1. **The equations don't change, only Omega.** No-slip on the true surface, pressure with the true boundary. Roughness needs no new term. Pressure drag and the stress of the steady flow around elements are outputs.
2. **Total force** on the solid = G x fluid volume. It fixes the plane for the wall stress (mean height), not the origin of the log law.
3. **Flow rate without knowing any drag.** Let w be the slow (Stokes) flow through the same rough channel: -nu lap w + grad q = e_x, div w = 0, w = 0 on the solid. Multiply each equation by the other's velocity and integrate:

       ∫ U_x  =  G ∫ w_x  +  ∫ <u_i u_j> d_j w_i ,     u the whole velocity, steady part included.

   Pressure on the elements has dropped out. w is pure geometry. Over a smooth wall this is the known identity that weights -<uv> with the distance to the centre. Published for flat walls with slip patterns (Sbragaglia & Sugiyama 2007) and for smooth ducts of any cross-section (Modesti et al. 2018); not found for 3-D rough walls.
4. **Power:** G ∫ U_x = nu ∫ <|grad u|²>, over Omega.
5. **Low roughness.** If the roughness function can be expanded in the height h (assumed), then for a surface that is statistically the same everywhere the first order is only the mean height, and the second is
   **∫ E(k) K(k) d²k: the height spectrum times one kernel K, the same for all surfaces.** Reason: a quadratic form that doesn't care where the surface starts is diagonal in waves. Skewness enters at third order. K comes from the smooth-wall flow alone.

**Not exact, though often used:** that the outer flow feels only one number of the wall. It needs k much smaller than the channel. Grit and graphite have k/H of 1/12 to 1/6 at Re_tau 90 to 240: there is no log layer, and the whole channel with
its true walls is the problem.

## 4. What a rough wall asks of the common equation (touches all pieces)
- **The object grows.** Averaged in time over one surface, the mean flow is U(x,y,z), three-dimensional, and R links waves that differ by a wave of the surface. "One R per wave" is gone. **The exchange has to be written without waves along the wall.** Forms 7 and 8 use the
  operators P, Q and V, which exist for any Omega, but count their triads in waves.
- *(Corrected in [no_waves.md](no_waves.md), section 5: too strong. The counting is unique if the average is over time over one surface.)* **Forms 7 and 8 have no unique meaning on a rough wall.** The steady flow around the elements can be counted in the mean flow (average over time) or in R (average over many random surfaces too). It is one physical flow. In forms 7 and 8 the
  mean flow is left out of the fading and R is in it, so the two countings give two exchanges. Besides, a steady motion never forgets, while their memory makes everything in R forget.
  **Demand, proposed for all pieces: moving a steady flow between U and R must not change the answer.** It belongs to pieces 1 and 2. By reading of the two forms, not computed.

## 5. The assumption that broke in each earlier try
| Try | What broke |
|---|---|
| Origin shift proportional to k_s (Result 39) | that one length does the work of both mixing and damping |
| Protrusion switch (Result 49) | that height statistics alone set the onset; it needed a fitted number |
| Shift from the roughness function (D90) | nothing; it carries a measured number through and predicts no roughness effect |
| Colebrook's and four other transitions in k_s+ | that k_s+ is enough. Proof B says it can't be |
| Drag balance at one height | that the smooth profile, shifted, holds among the elements |
| Balance through the element layer | that the two ends fix the path; mixing among the elements stayed open |
(The remark on proof B in this table holds for all surfaces together, not for the six rows.)

All replaced the flow around the elements by a guess. None started from the shape.

## 6. The benchmark's wording: for Ada, and only the judge changes it
**Ruled 2026-12-25; the wording in force is in `b1d/SPEC.md` section 12.** Inputs are read from `b1d/rough_inputs.json`. The leak of item 3 is approximate, and other fields of `rows.json` leak more.
1. **Give the shape as input** where it is published: grain layer, height map, or height distribution and spectrum. Keep k_s for the standard models, which are defined with it.
2. **The two G24 rows** with k_s as input test only whether a rule undoes the source's fit. Say so beside them.
3. **A leak.** In `b1d/rows.json` the five pipe rows list both Re_D and k_s+ under `parameters`. With r/k these two give lambda by algebra. `case_inputs` is clean. Whoever may not see targets should be pointed to that field only.

**How well must a shape be known?** d(lambda)/lambda = -2 dC/U_b+, C the log intercept. With U_b+ between 10 and 20, 2% in lambda is 0.1 to 0.2 in C, or 4 to 8% in k_s. If the unrecorded packing of the sand moves its k_s by more, that uncertainty belongs in the
row's limit.

## 7. Routes, to be tried in this order
Each gets its prediction and pass mark pushed before a program runs.
| Route | Physical claim | Paper test |
|---|---|---|
| **1. The wall's height spectrum** (idea known in meteorology with fitted constants; a kernel without them was not found) | low roughness is a stirrer that never forgets: each wave of the surface drives a steady flow, and the losses of all waves add | the kernel K in the viscous limit, which is exact, against a direct Stokes solution; then additivity on published low-slope surfaces off the rows |
| **2. The true shape** | roughness is nothing but the domain; the joined equation in Omega gives everything, sand's 8.5 included | write the exchange without waves; show it returns the smooth-wall form when the wall is flat |
| **3. Two balances** | force and power (items 2 to 4) with the best possible flow bracket the drag, with no closure at all | the bound for one simple element. Published general bounds lie far above measured drag, so this route is last |

Route 1 may reach the Barros rows (slopes 0.09 and 0.14). It can't reach sand. Whether it is allowed at a crest height of tens of viscous lengths is its first question.

## 8. What counts
- **Solved:** the roughness function from the shape alone, for sand (8.5 as output) and for two surfaces of different kind off the rows, blind, nothing chosen on any of them.
- **Proof that a row can't be met:** its published shape allows answers further apart than its limit. **Not shown for any row.** Candidates: sand (packing) and Barros (one free cut-off). To be tested by computing the spread over the allowed shapes.

## 9. Sources of this page
Archive: a librarian's search found no earlier attempt here to compute drag or k_s from a shape, and no earlier proof of what k_s can or can't decide. She points out that SPEC section 9 (22 December) lets version 2 import 8.5 while the owner's rule of
24 December forbids measured constants: **the two pages contradict each other, for Ada.**
Literature: [prior-art report](../../prior_art_reports/rough_height_spectrum_before.md), shallow. The conclusion of proof B is known from data; the argument was not found. The demand of section 4 was not found for wall closures.

**Done since:** [height spectrum in the viscous limit](spectrum_viscous.md).
**Now ruled elsewhere (Ada, 25 December):** no import of 8.5; the shape as input is allowed with conditions.

## 10. Before any solve on a rough wall, off the rows included
Shape files, one per surface, with source, page and height datum, pass a judge's gate. One grain layer serves all five pipes: moving the packing moves all five together, exactly as 8.5 does. **I have seen the pipe values, so somebody who hasn't must fix the sand's nominal packing and its alternatives.**
Open for the files: Nikuradse's radius (which plane), the G24 datum from the shape and not from the source's flow, number and seeds of random twins, and whether the grit map is the simulated one.
**Also done:** [inertia in the kernel](spectrum_inertia.md) and [the equation without waves](no_waves.md).

## 11. Shape files, ready for the gate (2026-12-25)
Written by Linnea from an extract without results: [data/rough_shapes](../../../../data/rough_shapes/README.md); 47 marks pass, 11 miss, log replayed by me. I made no choice in them. **Points for the judge, without a recommendation:**
1. Sand coverage 0.39 is a count of about 25 grains in one photograph that may not show a wall. The listed diameters lean to a denser layer. All five pipes hang on it.
2. The plane of the pipe radius was changed from "before" to "after coating" between runs, on the listed diameters.
3. Barros p05 fits no reading of its source below 1 mm and is built by a fallback the pre-set rule didn't foresee; p15's printed k_a and k_rms contradict each other.
4. G24's slope is 4 to 7% below the source's; four of six twins miss the 5% mark.
5. Is a surface whose marks miss admissible as "the published shape"?

## 12. After the gate (2026-12-25)
[Ruling](../../judge/rough_shape_files_gate.md): graphite passed; the other five passed with conditions. All conditions are in the files (7b5eb460); I checked them one by one against the report, no nominal changed, log replayed. The shape files are frozen with limits.
**Whoever solves on them:** graphite "from the published map"; grit the same with its label; G24 and Barros "from random twins with the published statistics, except those listed"; sand "from an assumed sand layer". All listed alternatives are solved, for sand with one choice in all five pipes, coverage 0.32 and 0.82 each with every radius reading.
A pass counts only if no alternative misses. A miss on sand or p15 refutes a rule only if all alternatives miss.

**State of piece 4: resting.** It needs an exchange that works next to a smooth wall (pieces 1 to 3). Then, in this order: low roughness by the second-order route (sections 3.5 and 7, [no_waves.md](no_waves.md) section 6), with F' - F/S as the first thing to put in; then a blind test on surfaces off the rows; the 13 rows last.
**Not done:** no roughness function from any shape; the comparison of M with Tuck & Kouzoubov (1995); how a height map enters a 1-D solver.
