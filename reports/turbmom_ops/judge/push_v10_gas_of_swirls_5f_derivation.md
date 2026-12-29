JUDGE REPORT  mode=DERIVATION  item=v10 gas of swirls, section 5f  commit=f88b3b387c5c277b33800e171ea5f2f444ae229a
Judge: Torunn
VERDICT: UNSOUND (the formula itself is sound with limits; several readings and both conclusions drawn from it say more than it shows)
In one sentence: the integral is correct, but it is one exact way of writing the push at ONE place, and the page reads single elements of it as what happens between two bits of fluid or two swirls.

PER ITEM
 A  Statement 6 ............ formula sound with limits; stated reason incomplete; wall clause unsound as worded
 B1 even in g .............. integrand: sound. "approach slowed, parting sped up": unsound. "lopsided averages only": unsound
 B2 no net push ............ algebra sound; meaning very narrow (with limits)
 B3 no length .............. sound for the kernel; "can't supply the distance" sound with limits
 B4 no loss ................ sound with limits
 B5 nothing at one place ... first sentence sound; "a meeting needs r, strength g at r" unsupported
 C  card K1 ................ arithmetic sound; reading partly fair; "not taken up" is a choice, not a refutation
 D  no distance ............ does not follow for swirls; 5e and 5f disagree
 E  prior art .............. not found in our record; very likely known (from memory, unverified)
 F  choices ................ none of 5f's is listed

FINDINGS (most serious first; page = reports/turbmom_ops/push/v10-gas-of-swirls/page.md)

 1. [decides B1] page:84. "Approach is slowed, parting is sped up" is false for two bits of fluid. The kernel term is what one volume d3x' at x' adds to the push at x. The change of the approach speed of x and x' is the sum over ALL other places at both, plus the geometric term |g_across|^2/r; the mutual element is of measure zero. Check: periodic divergence-free random field, seven low modes, exact pressure, pairs with g within |cos|>0.95 of the line. The pressure difference speeds the approach or slows the parting (n.(a-a')<0) in 31% of pairs at separation 0.3, 32% at 1.0, 33% at 2.0. The claim needs 0%.

 2. [decides B1, C, D] The "push between two places" is not fixed by the equations. The same push is exactly -grad p(x) = (1/4 pi) int n Q(x')/r^2 d3x', Q = d_i u_j d_j u_i: also a sum over single places, with push along the line, away or towards by strain against rotation at x', not by the direction of g. On the script's kind of field both give [-0.0442 -0.1445 -0.0922], yet they give opposite along-line signs on 60% of the volume with r<3. (Among integrands using only g and r the page's form may well be the only one; I did not prove it.) So "motion across the line pulls them together" is a property of the chosen writing. page:80-84 does not say so.

 3. [decides B1] page:84 and page:117, "a loss of approaching speed can only come from ... lopsided averages", "Whatever damps in a meeting is in the lopsided averages of g, not in the push". Viscosity is left out: nu lap u is linear in u, odd under reversal, and damps at an instant. With a mean flow, pressure is even only under reversal of the WHOLE velocity; in the fluctuations the mean-gradient (rapid) part is linear, so odd.

 4. [limits A] page:82, the reason. With the usual reading (ball about x cut out, then shrunk) the terms with u(x) once do NOT add nothing. They equal (4/5) u.S in size (S = strain at x): computed [0.0445 0.0779 -0.1101] against u.S = [0.0556 0.0974 -0.1376], unchanged for ball radius 0.1, 0.01, 0.001. By hand: div u' = 0 turns the term into a flux over the small ball, whose first-order part survives. It is cancelled by the point (delta) part of grad grad grad (1/r), which the page does not mention. The reason holds only if the derivative is taken in the distribution sense, point part included. The final formula is right: its integrand is absolutely integrable at r->0 (g ~ r), and at large r for any bounded u.

 5. [limits A] page:78, "(or for the part of the push that comes from places away from walls)". (i) Read as "sum only over places away from the walls": wrong. On a cut surface inside the fluid u'.n is not zero, so the u(x)-once terms do not drop. (ii) Read as "the volume-integral part over the whole fluid": it holds for no-slip plane walls, and I believe for a pipe, where the integral of the kernel over the fluid vanishes. It fails in general, e.g. outside a sphere: that integral is minus the same integral over the ball, a dipole-field gradient, not zero, so u(x)u(x) survives. In every wall case a surface part of the pressure comes on top. The page gives no argument for either reading, and the script checks no wall.

 6. [limits A] Mean flow and periodicity. "Dies away" excludes periodic, homogeneous and sheared flow, yet page:84-89 applies the result to all three. My check: it does hold for a periodic field (error against Fourier 6.8e-3, 6.8e-4, 3.2e-4 at outer radius 10, 20, 30). It does NOT hold with a general uniform mean gradient: for solid-body rotation or pure strain g depends only on x - x', the sum over shells is zero by oddness, and the true push is -(A.A)x. It is right for plain shear (A.A = 0). Convergence is not discussed on the page.

 7. [limits B2] page:85. 15/3 - 6/3 - 3 = 0 is right when <g g> is a multiple of the identity. But (a) ANY <g g> that does not depend on the direction of n sums to zero over directions, so roundness is not the point for the total; (b) a smooth divergence-free field does not have round g at a given separation: in isotropic turbulence D_LL differs from D_NN, and the mean integrand along n is 6 (D_LL - D_NN)/(4 pi r^4), not zero (it cancels only after summing over directions). "Nothing is left" must not be read place by place.

 8. [decides D] page:86 and page:90 ("For 5e"). "The kernel holds no length" is true. "Pressure gives no distance between swirls" does not follow. Swirls have sizes and strengths, so a scale-free law can keep two of them apart at a distance set by their sizes; that is inside "the flow's own state", so the sentence only says pressure adds no length of its own. Nothing about two swirls was computed, and finding 2 shows the place-pair terms are not a swirl-swirl force. "Left are the flow's own state and the walls" drops viscosity, which page:86 lists (nu/speed is a length), and does not name the driving (rates of the mean flow, rotation).

 9. [limits C] Card K1 is partly read fairly. Fair: arithmetic. I re-derived it: change of <v v> = -R/3 + (k I + R)/15 = -(4/15)R + (k/15)I; loss k/6 per meeting rate; in uniform shear <uu> = 3k/2, <vv> = <ww> = k/4, -uv/k = sqrt(5/32) = sqrt10/8. The script's 4e6-draw check agrees. Also fair: the card's map removes the line component with a change LINEAR in g, which an instantaneous quadratic push is not. Not enough: (a) a meeting takes time. The card's words are about the outcome of a meeting; a force that does not depend on velocity at all still turns approach into parting over an encounter (molecules). Evenness at an instant does not bear on it; the page half says so ("would need its own reason"). (b) <vv> = <ww> follows from any even return with no rapid-pressure part; the card itself lists "Not met: rapid shear", which the page omits. "Real shear flow doesn't show" it: no source or number is given on the page. "I don't take it up as it stands" may stand as a decision; it is not a test, and the page does not call it one.

10. [limits F, rule 11] page:92 lists no choice for 5f. Unlisted: writing the push with velocity differences instead of gradient sources (or any other exact writing); reading one volume element as "the push between two places" and as a meeting; the spherical order of the sum (matters once u does not die away); isotropic g at one separation as "round chances"; instant evenness as the test of a card about meetings; plain-shear <vv> = <ww> as a ground for not taking K1 up.

11. [minor B5] page:88. One velocity at one place: true of a smooth field (the card's "partner at the same place" is a modelling device it lists as not forced). "Its strength is that of g at r": no r is singled out; a shell r..2r gives order g(r)^2/r to the push at x, and the push is the sum of all shells.

12. [minor B4] page:87. <u.grad p> = 0 by homogeneity: right. Only the total over homogeneous flow; in wall flows pressure carries energy from place to place. It does not refute K1's words, which say the removed energy "goes to small sizes", not that pressure removes it.

13. [minor] push_between_two reproduces byte for byte. It tests one dying field at three points in free space only: nothing about walls, periodic or mean flow, or any of the five readings.

E, PRIOR ART. git grep over the repository (closed paths excluded) for pressure with "increment", "velocity difference", Constantin, Silvestre, Isett, "local formula", and reading v10_what_keeps_swirls_apart_before.md: no entry of this formula or of its evenness. From memory, not opened or verified: subtracting a constant velocity inside the pressure integral because div u = 0, giving a double-increment formula, is a standard step in work on the regularity of Euler pressure (Silvestre; Constantin, local pressure formulas, 2014; Colombo and De Rosa). Evenness is immediate, since p is quadratic in u. No novelty should be claimed; the page claims none, and has no prior-art line for Statement 6.

SAFEST WORDING
 A  "For smooth, divergence-free velocity that dies away (also periodic), in unbounded space, -grad p(x) = (1/4 pi) int [15 n(n.g)^2 - 6 g(n.g) - 3 n g^2]/r^4 d3x'. (Derivative taken as a distribution, point part included.) With walls there are surface terms, and the volume part takes this form only for special shapes such as plane walls. A general uniform mean gradient needs its own term."
 B1 "Written this way, what a place x' adds to the push at x is unchanged if g changes sign. Other exact writings share it out differently. It does not say whether two bits of fluid approach faster or slower. The pressure gradient as a whole is unchanged if the whole velocity field is reversed."
 B2 "With the same <g g> in every direction of n, or a round one, the mean of this expression summed over directions is zero."
 B3 "The free-space pressure kernel carries no length of its own."
 B4 "In homogeneous flow the mean work of the pressure gradient on the velocity is zero."
 B5 "At one place there is one velocity; a model that lets two meet there adds something not in the field."
 C  "K1's hand numbers are right. A change linear in g is not what the pressure push is at an instant; whether meetings lasting a time have that net effect is not shown either way. As written K1 has <vv> = <ww> in plain shear and no rapid-pressure part."
 D  "Pressure brings no length of its own. Whether it keeps swirls apart, at a distance set by their sizes and strengths, is not examined."

WHAT THE RESULT MAY CLAIM: the exact formula of A under its conditions; evenness of the whole pressure gradient under reversal of the whole field; no built-in length in the free-space kernel; K1's arithmetic.
WHAT IT MAY NOT CLAIM: that pressure slows approach or speeds parting of two places; that across-line motion pulls two places together; that only lopsided averages can damp; that pressure gives no distance between swirls; that K1's physical claim is refuted; that the formula is new.
NOT CHECKED: sections 1 to 5e except the lines quoted; no paper opened and no web search; the pipe case of finding 5 (by the constant-inside-a-cylinder property, not computed); uniqueness among g-only integrands; the rapid-pressure part with a mean gradient (angle average by hand only); measured <vv>, <ww> in shear (no data opened); tools/verify_logs.py not used (the script is stored as .py.txt, so I ran a copy with python3 and diffed the log: identical). No closed file opened.

HOW THE CHECKS WERE DONE (my own programs, seconds to a minute each, in a temporary directory since removed)
 - Finding 1: u = sum_m a_m cos(k_m.x + ph_m), a_m normal to k_m; p_k = -k_i k_j (u_i u_j)_k / k^2, a = -grad p evaluated at random points; 400000 pairs per separation, up to 20000 with |g.n| > 0.95 |g|; count n.(a(x)-a(x')) < 0.
 - Finding 2: field = curl of three Gaussian lumps; Gauss quadrature in r (mapped to infinity) and on the sphere; both integrands summed at x = (.5,-.5,.25); signs of their n-components compared cell by cell for r<3, volume weighted.
 - Finding 4: same field; int_{r>eps} of the terms linear in u(x) alone, eps = 0.1, 0.01, 0.001; S by central differences.
 - Finding 6: periodic field, shells of width 1 to radius 30, 80 x 160 directions, against the Fourier solution.
