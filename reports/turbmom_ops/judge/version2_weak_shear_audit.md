JUDGE REPORT  mode=AUDIT  item=reports/turbmom_ops/ideas/v2_weak_shear.md  commit=2d9cf5e
VERDICT: UNSOUND as a test that the fifth form fails. The arithmetic is SOUND.
Reason: A = -0.223 and B = +0.352 are right, but they belong to one special solution in an endless range of sizes. The equation also has an unforced solution that fades more slowly with k. Both parts together, in a range as short as the measured ones, give other values and the other sign of B. The headline "about three times too much momentum at small sizes" doesn't follow.

FINDINGS
1. [decides] The k^(-13/3) solution isn't the general one, nor the leading one at small sizes. The page and script don't mention this.
 - For lopsided parts k^(-11/3-x), the unforced linear problem has a solution at x0 = 0.584 (three quadratures: 0.5844). The forced one has x = 2/3. The determinant changes sign between them.
 - The committed exchange() and fade(), with only the exponent changed, agree: 0.092 at x = 0.58, -0.123 at 0.59, -2.09 at 2/3.
 - So the unforced part, whose size is set by the large swirls, dominates towards small sizes. Because x0 is close to 2/3, the forced coefficients are large and have flipped sign.
 - The source names neglected "zero modes" (the unforced part) as a possible cause of its own theory's misses (sec. V).
2. [decides] The demand compares different things.
 - Measured ranges are short: width k_t/k_b = 4.0 in the first simulation and below 5 in the wind tunnel for A and B (paper, sec. VI). The authors say those data should NOT be compared with the endless-range value.
 - Their own theory gives -0.120 and +0.009 in the endless range, so it fails both demands too. For short ranges they estimate about -0.1 and -0.3. This was already in the repository (v2_round_pieces.md, "Correction, same night") and is missing from the page.
 - Authors' cut-off model (lopsided part dropped below k_b), applied to the fifth form:
     k_b/k    0       0.01    0.03    0.05    0.1     0.2     0.3     0.5
     A      -0.223  -0.287  -0.672  +0.380  -0.053  -0.126  -0.155  -0.185
     B      +0.35   +0.74   +3.27   -3.81   -0.99   -0.63   -0.56   -0.53
 - Self-consistent version: A and B free functions of k over 3 decades, zero below k_b, two spacings:
     k/k_b    1.6     2.5     4.0     6.3     10      16      40      100
     A      -0.139  -0.158  -0.153  -0.139  -0.123  -0.109  -0.088  -0.074
     B      -0.43   -0.50   -0.53   -0.53   -0.54   -0.55   -0.59   -0.66
     moment. 0.46    0.50    0.46    0.37    0.28    0.18    0.02   -0.12
   This state is stable (all disturbances decay). With four other choices below k_b, B stays between -0.46 and -0.60 for k/k_b = 1.6 to 10. A and the momentum depend on that choice: at k/k_b = 4, A is -0.085 to -0.147 and momentum 0.05 to 0.42.
 - This is NOT a pass: it was made after seeing the data, B lies slightly outside the asked band beyond k/k_b of about 2.5, and the lower edge is crude. It shows that the "wrong sign" comes from the idealisation.
3. [limits] Possible trouble in the other direction. In my wide-range solutions the momentum falls with k/k_b and changes sign (near 40 with zero below k_b, between about 5 and 40 for the other choices). It depends on the large swirls and wasn't compared with data, so it is open, not a refutation.
4. [supports] Same equation, yes. Waiting time 1/(h_k+h_p+h_q), h with its own memory, fading ln(q/k)(a.k) with no pressure in it, first-order change of h, shear left out of the memory and exact in the linear term: all as v2_equation_5.md states without walls.
 Assumed but not on the page: zero viscosity, an endless range at both ends, a steady state, no unforced part. "Nothing is put in" is true for numbers, not for these assumptions.
5. [supports] A and B recomputed with my own code (wave-vector triangle coordinates, exact linearisation, closed-form forcing, own flux constant 0.19036 against 0.19039): Ko 2.0295, A0 0.7841, A -0.2230, B +0.3519, g -0.580, momentum 1.603.
 Signs, the shear dU_m/dx_n, the tensor form and the momentum factor (4 pi/15)(7A - B) agree with the paper's definitions. The published values are quoted correctly.
6. [limits] Well posed? Round state steady: yes. Within pure k^(-13/3): unique (determinant -2.09). As a problem over all k: not unique (finding 1).
 Largest and smallest swirls: both converge, but the largest only as (p_min/k)^(2/3), and after cancellation over directions. Cutting at 1e-2, 1e-3, 1e-4, 1e-5 gives B 0.73, 0.41, 0.36, 0.35. Swirls 1000 times larger still change B by 15%, itself a warning about comparing with short ranges.
7. [supports] The quadrature change is a repair, not a rescue. The old placement gives A = -0.196 and +0.014 on the two grids, as recorded; that is rounding. Log-spaced points with a cut-off reach the new values independently, and the repaired result still fails the author's demands.
8. [minor] "The demands weren't changed" can't be verified: script, log and page came in one commit.
9. [minor] Momentum 2.04 without the change of h is right (mine 2.044) but isn't in the committed log.
10. [minor] Steadiness is measured against a gain that grows without limit as the grid reaches larger swirls, so 1e-3 is an easy demand. It does hold.
11. [minor] Not blind; the page says so.

STATUS
 - Fifth form: NOT refuted, NOT supported. Only the pairing "endless range, pure k^(-13/3), equal to the measured A and B" fails.
 - Main idea (forgetting at the rate at which being carried changes size): untouched.
 - Flows with walls: untouched. The page itself says nothing follows for a channel.
 - Shear left out of the memory: no miss is established that it would have to explain.

MAY BE CLAIMED (exact wording)
 "Without walls and viscosity, in an endless range of sizes, the fifth form has one steady first-order solution proportional to k^(-13/3), with A = -0.223 and B = +0.352. These differ from values measured in short ranges. The equation also has an unforced solution that falls off more slowly (exponent -11/3 - 0.584), so these numbers don't describe a finite range, and the comparison decides nothing about the form."
MAY NOT BE CLAIMED
 - "It carries about three times too much momentum at small sizes", or "FAILS, wrong sign" as a verdict on the form.
 - That the form, its main idea or its choice about the shear is refuted or weakened by this page.
 - That the form agrees with the measurements (my short-range numbers are after the fact and depend on the lower edge).
 - Anything about channels or other walls.

RAN: verify_logs on the script (OK, 9 s); own code in this directory: own.py, own2.py, range.py, cross.py, bc2.py. Paper read in the open Tsukuba copy (secs. IV to VII.B in part).
NOT CHECKED: the paper's fig. 3; a real spectrum below k_b (I kept the round k^(-11/3) there); large shear; viscosity; the 1-D spectra of the high-Re experiments; any wall flow.
