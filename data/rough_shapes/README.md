# Shape files of the rough surfaces behind 13 benchmark rows

One JSON file per surface: `sand` (one grain layer for all five pipes), `g24`, `graphite`, `grit`, `barros_p05`, `barros_p15`.
Built and checked by `validation/turbmom_rough_shapes.py` (log beside it). No flow is computed, and no drag, friction or
equivalent roughness of any surface is in these files. Sources are quoted through
[sources.md](../../reports/turbmom_ops/pieces/rough/shapes/sources.md), an extract made without results; the writer did not open the papers.
Graphite and grit maps: Busse, Thakkar & Sandham (2016), doi:10.5525/gla.researchdata.356, CC BY 4.0 (see `../rough_surfaces_busse2017/`).

## Reading a file
`units`, `datum` (where y = 0), `r`/`height`, `Re_tau`, `bulk` (how the bulk velocity is formed), `source`, `recalled_flow_results`,
and `gaps`: each with ONE nominal choice, every alternative we know, and the words or the measurement without flow each rests on.
`layer` or `map` holds the numbers the script builds from. Random surfaces are stored as seeds, not as maps.

## Pass marks, written before the script was run
| Quantity | Mark |
|---|---|
| k_rms (S_q), k_a (S_a) | within 2% of the source, or half the source's last digit if that is larger |
| effective slope | within 5%, same rounding rule |
| skewness | difference at most 0.05 (generated surfaces), 0.02 (the two maps) |
| deepest trough k_md (G24), S_z,5x5 (maps) | within 5% |
| peak to trough k_t (Barros: mean over 10 lines of 50 mm) | within 10% |
| sand coverage | within 0.01 of the target |

A quantity imposed by construction is printed as "built in" and is not a test. A miss is reported as a miss; no choice is changed to remove it.
Known to the writer when the marks were set: the two maps' S_a, S_q, skewness (printed in their README); a hand estimate
of 0.41 for G24's slope with a spectrum per wave vector, 0.28 per ring (source 0.43); and that Barros p15's table has
k_a / k_rms = 0.60, which near-Gaussian heights (0.80) cannot meet.

## Second run: what was fixed before it (after Flora's answers, sources.md section 6)
The first run's result stays below. New since then: Figure 4, and Barros table 2 (statistics after a 1 mm high-pass).
- **Sand coverage:** nominal = union area of all traced outlines over the whole photograph, whatever it comes to.
- **Barros:** the 1 mm statistics are used only as a measure of how much height lies below 1 mm; the surface is never filtered.
  The filter is taken along the scan line (|k_x| < 2 pi / 1 mm), with a sharp edge; detrending of the scans is ignored.
  For each reading of the spectrum, both cut-offs are solved from the total slope and the high-passed k_rms (within 2%).
  Tests: high-passed slope within 5% (or half the last digit), and p05 and p15 cut-offs within 10% of each other.
  Nominal = the reading that passes most tests with p15 at its printed 40.4; a tie goes to the ring spectrum.
  All other marks are unchanged.

## Result of the first run (marks unchanged, no choice changed)
29 pass, 8 miss. Graphite and grit: every mark passes, at full size; the half-size tiled grit keeps the slopes and k Re_tau = 15.

| Surface | Miss | What it means |
|---|---|---|
| G24, three seeds | slope 0.400 against 0.43 (7%; 0.404 by spectral derivative) | with the nominal reading; a ring spectrum gives 0.27, so it is worse. Cause not found |
| Barros p05 | skewness -0.01 against 0.11 | the nominal field is Gaussian; the alternative "rank-mapped to Sk and Ku" was not built |
| Barros p05, p15 | k_t along 50 mm lines 151 and 164 um against 73 and 104 | every reading misses. The source's k_t/k_rms (2.8, 2.6) is far below a Gaussian line's: its definition of k_t is unknown |
| Barros p15 | k_a 32.1 against 24.3 um | the source's k_a/k_rms = 0.60 cannot be met by near-Gaussian heights; the table needs rechecking |
| Barros p15 | skewness 0.20 against -0.03 | four Gaussian tiles with few long waves |

Also open: the two Barros surfaces need different cut-offs under every reading, though they were made one way. The amplitude-filter
reading has no solution for p15 with the lowest wave set by the tile. G24's row names (k+ = 75, 100) match H counted from the mean
height; the source's words give 79.9 and 106.5.

**Not built:** spheroid grains, size spread, lacquer fillet, rank-mapped Barros heights, printer steps, other plate datums.

## Table of gaps
| Surface | Gap | Nominal | Alternatives | Basis |
|---|---|---|---|---|
| sand | grain shape | sphere of diameter k | prolate spheroid lying flat, short axes b = c = k, a/b = 1.43 (b/a = 0.70), random azimuth; the same with a/b = 1.56 (b/a = 0.64) | sieve openings 0.82 and 0.78 mm (intermediate axis) and the thickness gauge on grains resting on a plate (short axis) both give 0.8 mm, so b and c are about equal (our inference). b/a: projected axial ratio of silica sand, 0.64 (smaller) and 0.70 (larger), arXiv:2101.11837 (another sand, not Nikuradse's). Angular grains: no measurement used. |
| sand | size spread | one size, k | uniform from 0.975 k to 1.025 k (the 0.78 to 0.82 sieves) | p. 6 sieves and mean; sieve widths of the other grain sizes are not in the extract |
| sand | coverage (fraction of wall covered by projected grain area) | PENDING a count in Figure 4 (p. 47); until then 0.547, random sequential adsorption | 0.547: grains stick where they first touch wet lacquer and do not move (random sequential adsorption; jamming value 0.547069 for disks); 0.82: dense random packing of disks, if the column of sand pushes grains together (2D random close packing 0.82 to 0.85); 0.907 hexagonal is an upper bound, not an alternative: p. 7 'voids exist between the grains' | p. 6 'filled with sand, which was then allowed to flow out'; p. 7 'voids exist between the grains'; values are pure geometry |
| sand | layers | one | none | the sand not stuck flows out; the second lacquer is applied to an emptied pipe |
| sand | embedding depth and lacquer | grain rests on the wall, not sunk: top at y = k | a lacquer film of unmeasured thickness t above the contact point: projection k - t (no value, none measured) | p. 7 'projection k is equal to the grain size'; on a flat plate 'this average projection agreed with the original measurements of the grains'; section I.4 'no thicker than the penetration of these grains into the lacquer coating' |
| sand | under the grains | the solid sphere with its overhang (grain list, not a height map) | lacquer or capillary fillet fills the wedge under each grain: height map with no overhang | p. 7 lacquer poured again and emptied after the sand |
| sand | the plane r is counted to | the bare brass wall (diameter weighed before coating) | diameter weighed after coating: r is the volume-equivalent radius, so the wall sits at r + coverage*(2/3)*k (spheres, t = 0) from the axis | p. 6 gives the water weighing for the 'drawn brass pipes'; p. 7 'After the treatment just described the pipes were ready to be measured' does not say whether the weighing is meant |
| sand | mapping the flat layer on the pipe | wrap on the wall, arc length kept there | arc length kept at the grain centres (radius r - k/2) | not stated; a 3 per cent difference in the spacing around the pipe at r/k = 15 |
| g24 | E_k(q) = C0 (\|q\|/q0)^-2 | power per wave vector | power per ring of \|q\| (ring spectrum q^-2) | the source writes q = (q_x, q_z), the wave vector |
| g24 | 'heights beyond 1.2 times the 99% interval are left out' | Gaussian truncated at +-3.0 sigma (1.2 x k99/2 = 0.06 H), imposed by rank order | truncated at +-3.09 sigma (1.2 x 2.576 sigma); values beyond the limit set to the limit (clamped) | source's words; k99 = 0.1 H |
| g24 | last step of the iteration | heights (distribution exact, spectrum approximate) | spectrum last | Perez-Rafols & Almqvist 2019 as described: repeat until both hold within an unstated error |
| g24 | what H is | deepest trough to centre plane | mean height to centre plane (k = 0.1 of that) | nominal is the source's words. CONFLICT: with them k+ = 0.1 H u_tau/nu = 79.9 at Re_tau 750 and 106.5 at 1000, the benchmark rows are named kplus75 and kplus100; asked |
| g24 | plan size | 4 H x 2 H | 8 H x 4 H (the source's largest runs) | source: 4 H x 2 H at Re_tau 750; size at 1000 not in the extract |
| g24 | map and seed | random twins, seeds 1 to 3 | none | not published |
| g24 | grid | dx = 0.01 H | none | about 8 points per shortest wavelength |
| g24, graphite, grit, barros | the second wall | the same map mirrored in the centre plane (no shift) | the same map shifted by half a period in x and y; for random twins: an independent realisation (next seed) | the extract says both walls are rough and does not say how the upper one is made; asked |
| graphite | is the 2018 map the 2017 map | 2017 map at full size for both rows | a different filtering of the same scan (not available) | name, k/delta and plan size agree; not stated in the extract |
| graphite | how S_z,5x5 is cut | the map cut in 5 x 5 equal rectangles, mean of max - min | none | 2017 table 1 names it; definition not in the extract |
| grit | is the 2018 map the 2017 map | the same map | a different filtering of the same scan (not available) | name, k/delta and plan size agree; not stated in the extract |
| grit | how S_z,5x5 is cut | the map cut in 5 x 5 equal rectangles, mean of max - min | none | 2017 table 1 names it; definition not in the extract |
| barros p05, p15 | what P is the slope of | ring spectrum E(k) ~ k^P (amplitude per wave vector ~ k^((P-1)/2)) | power per wave vector ~ k^P (amplitude ~ k^(P/2)); amplitude filter H = k^P, the source's recipe (power per wave vector ~ k^(2P)) | the source says both 'transfer function, H = kappa^P' and 'obeys the imposed power-law slope power spectrum (E(kappa) ~ kappa^P)'; nominal reads E(kappa) as a ring (equally: line-scan) spectrum, the usual meaning of E(k) |
| barros p05, p15 | lowest wavenumber | one wave per 108 mm tile | a higher cut, unknown: needed for the amplitude-filter reading of p15 | tiles of 108 mm, printed with different phases |
| barros p05, p15 | highest wavenumber | solved from the measured ES and k_rms (sharp circular cut) | none | no cut-off stated; both numbers are measurements of the surface without flow. ES is then not a test |
| barros p05, p15 | height distribution | Gaussian (random phases) | rank-mapped to the measured Sk and Ku | 'Gaussian heights'; table Sk, Ku |
| barros p05, p15 | printer and casting | not applied | heights in steps of 16 um, lateral resolution 40 um | printer 34 um lateral, 16 um vertical |
| barros p05, p15 | where the plates sit | mean height at y = +-12.5 mm | crests at +-12.5 mm (plate proud of the duct wall removed); troughs at +-12.5 mm | test section 25 mm high; the plates form top and bottom wall; no datum stated |
| barros p05, p15 | 2 x 2 panel | four tiles with their own seeds, then repeated | casts repeated along the duct in another order | four tiles with different phases; 20 casts |
