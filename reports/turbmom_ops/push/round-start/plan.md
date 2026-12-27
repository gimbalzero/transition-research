# Does an ordinary round start in shear give impossible averages? Additions to the plan (Torhild, 27 December 2026)
The plan is section 3 of [possible-from-start](../possible-from-start/plan.md), with its lines, words and errors as written, plus Ada's four additions. Written and pushed **before any run at S > 0**. Status: exploration, one hand, one net family; for the judge.

**Ada's additions.** (1) tau0: when the energy-weighted mean of the largest stretch of G_k(t,0) over the energised waves first falls to 1/e, S = 0, no cap, W 3, 64 ages. (2) Everything once more with 1c's cap on the form's own fading: L <= -.001 and |L| >= 3d gives "Even with the cap this start gives impossible averages on this net", otherwise "With the cap none found", no proof. (3) How often the cap acts, no line. (4) Order: known answers, S = 0, settling, words.

**What the plan left open, fixed here**
| Open | Fixed |
|---|---|
| Shape and strength of the start | R = f P with the same f for all 26 waves with n² <= 3; each speed component has mean square 1. nu .05 |
| "The total at the start" | sum of tr R over one of each pair k, -k, as in the judge's programs, so L can be held against -.066 and -.043. Over all waves L would be half |
| tau0 | weights: energy at the start. 64 ages span exactly 2 tau0, so found by repetition: **1.49648** |
| "W = 5 if the first two differ" | W 5 is run for every case; it costs a minute. Finest: W 5, 64 ages |
| d, "three largest changes" | the three there are: W 4 to 5, 32 to 64 ages, dead to linear beyond the net (at W 5, 64 ages) |
| "Same wave" | up to k to -k and x3 to -x3; at S = 0 up to all turns of the cube |
| "L" | over all solved waves and all times 0 to 2 tau0. Empty waves start at 0, so L <= 0 always |
| One word for three shears | first line met at one S: the first word. Second line met at all three: the second. Else "Not settled" |
| Fading from partners beyond the net | all partners q in the net fade k, also where k + q lies outside, as in `form.c` and the judge's program |
| Control (a) | d <= .001 asked too: with a large d it would say nothing |

**Program** (`run/joined.c`): (3) to (8) with C = G R joined to the exchange, both stepped together; trapezoid, linear motion exact, two corrections a step. Same equations as `own.py`, written anew in 2x2 frames; the mirror x3 to -x3 halves the waves.
**Checks that must all be there and met**, or `read.py` prints no word: the known answers (`run/controls.py`), the cap's map proven least on 20,000 random pairs, W = 1 box in shear against the judge's program, exchange sum 1e-12 in every run, cube symmetry at S = 0.

**Seen before this was written:** the known answers, tau0, that the program runs. L at S = 0 wasn't read, nothing was run at S > 0 from this start.
**Found on the way:** `form.c`'s own cap map isn't the least one where an average is nearly empty (one known answer missed because of it). Replaced here by the judge's construction. Whoever uses that option in `form.c` should know.

**Amendment, 07:46 UTC, before any L at S > 0 was printed.** The first reading gave no word: at S = 4 with the cap the exchange sum was 5e-11 to 1e-9, line 1e-12 (`logs/read_first_missed.log`). Cause (`why_sum*.log`): waves with n3 = 0 are their own mirror image; rounding gives them a forbidden part, which grows late in these runs, and the sum over mirrored pairs then no longer cancels. On all waves, without the mirror, the sum is 6e-16 to 9e-16 and the averages differ by at most 1e-8 of the total (W 3 and 4). So these five runs are repeated on all waves. Equations, start, nets, lines and the 1e-12 stay. The first five are kept in `saved/missed/`.
