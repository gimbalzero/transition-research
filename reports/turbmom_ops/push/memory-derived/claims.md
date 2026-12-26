# Item for the judge: memory under shear (branch `claude/push-memory-derived`, 2026-12-26)

Written by the lead from the reports beside it. "1c" means form 1c **without its cap** throughout. First order in a uniform shear S, switched on in a round, steady, stirred state. C1, C2: momentum and direction in small swirls, as in `ottokar/report.md`. Screen-grade.

## Claims, in the words we want to use
1. "In a round steady state, a memory rate that is one number per size and depends smoothly on the gradient can't change at first order in weak shear." (`roswitha/card.md` section 1, `annika/report.md` a1)
2. "In every closure in which three scalar memories multiply, a trio with one very long partner has, in a round steady state, C2/C1 = (-1-s)/(7+s) for R ~ k^s, whatever the memory curve: 4/5 at -11/3." (card, section 3; test c1. The split is the published rapid-distortion answer, `prior_art_after.md`)
3. "Form 1c's settled answer to weak shear is not a constant of the form. It depends on the distance from the stirring, because an unforced lopsided part falls off as k^(-2/3 + 0.118), more slowly than the part the shear makes, k^(-2/3). So 0.408/0.035 may be quoted only with its distance, 3 to 11 times the stirring wave number."
4. "Kaneda's theory with shear in its memory has the same kind of slow part, 0.086 or 0.118 by the strength used." (one new program; the archive's program shows the drift, not the exponent)
5. "Whether the slow part exists is not decided by multiplying the memories but by how the memory answers lopsidedness: with the memory held it is slower by 0.05 to 0.07; in the closure of L'vov, Procaccia & Tiberkevich, where each wave's rate follows its own energy, it is faster by 0.01 to 0.03." (`roswitha/reply.md` section 2; one program, two of its four values printed in that paper)
6. "At the measurement's sizes, time and R_lambda (stirring wave number 0.006, S t = 2, stirring kept) form 1c gives C1 0.243, C2 0.133. That, and not the endless value 0.755/-0.162, is the fair partner of mark 2.2. The endless value may not be compared with it."
7. "At S t = 2 the answer depends strongly on the stirring wave number: C1 0.146, 0.243, 0.363 and C2 0.178, 0.133, 0.085 at 0.004, 0.006, 0.009 (R_lambda 381, 287, 216). So how the simulation was stirred matters to the mark."
8. "Published exponents for real turbulence don't say whether it has a slow part." (`prior_art_after.md`)
9. "No law for the memory under shear was found. On the route tried, trios with like-sized partners need the average of four swirls. Whether the two gaps of form 1c have one cause is open." Form S is dead by its lines (d4), under assumption 1 with choice 2.

## The two programs for claims 3, 6
| | First (Annika) | Second (Ottokar) | Line in `second_code.md` |
|---|---|---|---|
| Ko | 1.7224 | 1.7222 | 1% |
| Endless, pure form C1, C2 | 0.7556, -0.1629 | 0.7545, -0.1623 | 0.03 |
| Unforced exponent above k^(-2/3) | 0.1184 | 0.1184 | 0.01 |
| Stirred at 6e-6, near 3, 300 and 1700 to 3000 k_f: C1 | 0.503, 0.204, 0.029 (2971) | 0.505, 0.208, 0.033 (3000) | 0.03 |
| the same, C2 | 0.031, 0.154, 0.251 | 0.029, 0.152, 0.249 | 0.03 |
| S t = 2, stirring 0.006 | archive, Solvei: 0.245, 0.133 | 0.243, 0.133 | 0.015 |

Case D has no first number: it is Ottokar's alone. The page for the second code was written by the lead and quoted no result; its shear value was corrected before use (c984346).

## Search of our own work
Words: unforced, zero mode, distance from the stirring, homogeneous solution, anomalous exponent, return to round, slow tail. Hits that bear on it: `ideas/v2_weak_shear.md` and `judge/version2_weak_shear_audit.md` (the fifth form has such a part, exponent -11/3 - 0.584); `judge/weak_shear_miss_design.md` (settled Sigma); `pieces/memory/large_as_main_flow.md` on `claude/piece-memory` (the counting demand). None for 1c or Kaneda's theory.

## Not claimed
Anything about the small box, its gap, walls, slopes, real turbulence, the capped form, or that 1c passes or fails weak shear anew.
