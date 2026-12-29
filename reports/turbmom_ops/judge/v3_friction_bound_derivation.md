JUDGE REPORT  mode=DERIVATION  item=v3 friction bound  commit=564c9509eee4adce09525e7f3cf71c3263ef3353
VERDICT: SOUND WITH LIMITS
The inequality and its proof are correct, but the continuity remark that reads it as "pattern at the wall" does not follow, and two later statements lean on that reading.

BY CLAIM
1. Statement and proof: SOUND.
2. Exponents and table: SOUND with the conditions in finding 4; the wall-layer row is a heuristic (finding 5).
3. Remark on B: does NOT hold as written (findings 1, 2).
4. Point 1: holds only in restricted form (findings 1, 4, 6). Point 2: holds. Point 3: an observation, not a result (finding 7).
5. Decision: a choice, rightly marked "mine"; its cost argument does not follow (finding 3).

FINDINGS (most serious first; F = reports/turbmom_ops/push/v3-motion/friction_bound.md)
1. [decides claim 3] F:22 "B is half the size of d2v/dy2 at the wall" is false for the B of the Statement. That B (F:9-11) bounds <v^2>^(1/2)/y^2 over the whole layer 0..d0, with d0 >= (3 nu/2B)^(1/3). It is at least half the wall value and can be far larger: v = f(x,z)(b y^2 + c y^3) has wall value b but needs B = b + c d0. Continuity gives d2v/dy2 = -d/dy(du/dx + dw/dz) at each height, so B is controlled by the shear gradient throughout the layer, not by the wall's own. The bound therefore does not show that anything AT the wall must be large. The two agree only if v/y^2 is near its wall value up to d, which is an unstated assumption.
2. [decides claim 3] F:22 "a >= 2 asks for shear and pattern at the wall of the size viscosity sets there" is not shown, even granting finding 1. The wall value fixes only an rms of d(shear_x)/dx + d(shear_z)/dz, a product of shear size and inverse length. Re^2 can be had as shear Re with length 1/Re (the page's reading), or as larger shear varying over longer lengths. Nothing on the page bounds the wall-shear fluctuation by its mean, so large shear alone is not excluded. Being an rms, it may also sit in small patches. I did not show that any Navier-Stokes solution does either.
3. [limits claim 5] F:35 "its wall pattern would have to sharpen by itself as Re^2 ... then its net grows as a simulation's does near the wall, and it is no longer an object much smaller than the flow". The part that follows: with M of order U and the layer condition, B must reach order Re^2 near the wall. The rest does not: B measures no along-wall length (finding 2) and says nothing about how much of the wall needs a fine net, so neither the net's growth nor the size of the object is derived. "If it fades, that speaks for one family only" is right. The decision is legitimate as a judgement about cost and likelihood, not as a consequence of the bound.
4. [limits claims 2, 4] Conditions missing where the conclusions are drawn.
   (a) F:19 "under the conditions given": the layer must reach far enough, d0 >= const Re^(-(1+a)/3), i.e. 1/Re at a = 2. F:9 does not say whether d0 may shrink with nu; the proviso on F:13 is what carries this.
   (b) F:25 (point 1) omits "M stays of order U". M is an assumption about the motion, not implied by the wall speed; a family whose rms u grows with Re is not covered.
   (c) "B" in point 1 is the layer bound, not the wall curvature (finding 1).
   With these, point 1 is true and understated: not merely "without end" but at least as Re^2 (up to logarithms if friction fades only logarithmically). Every a < 2 does give fading; it is not only a limit statement.
   Averages that exist and do not drift are stated; transients are outside. The walls are stated (u from the lower wall). The same argument works from the upper wall with u relative to it, so keeping friction needs large B at both walls (the page does not say this). A spanwise mean flow does not enter the x balance.
5. [limits claim 2] F:21 wall-layer row. With v ~ U y^2/(h delta) inside a layer delta ~ Re^(-1/2) and no larger than U y/h above it, B ~ Re^(1/2) and p >= 1/2; I agree. This assumes the wall shear varies over the gap's size EVERYWHERE. Separation or eruption regions of narrower width are not examined, and B (an rms) could then grow faster. The row is an estimate for an assumed layer, not a consequence of "a Prandtl layer".
6. [limits claim 4] Channel and pipe. The setting is Couette only (F:7), yet point 1 and the decision (F:25, F:35) speak of exact motions and upper families generally, and the families at stake include channel and pipe (friction_of_exact_motions.md). Not on the page. My own check for the channel: the mean stress is t(1 - y/h), so t(1 - d/2h) <= nu M/d + M B d^2/3, the same powers. It needs M of order the bulk speed, which is a different condition at fixed bulk speed than at fixed pressure gradient. I did not check the pipe. With flow through the walls (the suction case) the argument fails.
7. [minor] F:27 "A real turbulent wall layer meets it: B ~ u*^3/nu^2" is near-wall scaling from measurement or simulation, with no source and no label. With B = c u*^3/nu^2 the bound reduces to u* <= const M, so "silent on the logarithm" is right.
8. [minor] programs/check_bound.py checks only the minimisation and the exponent. It does not check the momentum balance, the Cauchy-Schwarz step or the layer average. I did these by hand and they are correct: the constant is 1.5 (2/3)^(1/3) = 1.3104, and "1.32" is a safe rounding.

PRIOR ART / RECORD
I found no statement of this bound, or of one containing it, in judge/, prior_art.md, prior_art_reports/ or turbmom_derivations.md (keyword search, so not exhaustive). The record has a different kind: background-method bounds (prior_art.md, backlog I14), which need no condition on v and tend to a constant. They neither contain this one nor follow from it.
Standard knowledge, FROM MEMORY and unchecked: averaging the stress over a strip at the wall, using no-slip and continuity, is a textbook device (Seis 2015, listed in papers.md, and Kato's 1984 boundary-layer criterion are related). Treat it as not new. The page claims no novelty.

WHAT THE RESULT MAY CLAIM
In plane Couette flow with statistically steady smooth motion: if rms u <= M and rms v <= B y^2 out to d = (3 nu/2B)^(1/3), then wall stress <= 1.32 M B^(1/3) nu^(2/3). So with M of order U, friction that does not fade requires rms v / y^2, somewhere within about a viscous length of a wall, to reach order Re^2 (at both walls). It is a necessary condition only, for steady, periodic or chaotic motion alike.

WHAT IT MAY NOT CLAIM
That B is the wall's curvature; that wall shear and along-wall pattern must both be of viscous size; that fine along-wall structure is forced; that a solver's net must therefore grow like a simulation's; that it covers channel or pipe as written; that a Prandtl layer in general gives p >= 1/2; anything about whether motions that keep friction exist; novelty.

NOT CHECKED
The published p values in friction_of_exact_motions.md and the papers behind them. No paper was opened. The pipe version. "What it replaces" (F:30-32) as history. tools/verify_logs.py was not used (the script has a .out, no .log); I ran a copy of it, and its output is identical to the committed check_bound.out. Closed, sealed and scores files and runs/v3 were not opened.
