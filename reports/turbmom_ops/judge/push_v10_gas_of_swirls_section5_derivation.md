JUDGE REPORT  mode=DERIVATION  item=v10 gas of swirls, sections 5a to 5d  commit=830f61b07482cef14ed87d0026f8ae6a757f8b93
Judge: Ragnfrid
VERDICT: UNSOUND (as a whole; the identities in 5a and 5b and the short-time argument in 5c hold with limits, several words drawn from them do not)
One sentence: 5a's split is exact but is one of several exact splits by origin, and another one does not die out, so "forced, and gives nothing" does not follow.

Page = reports/turbmom_ops/push/v10-gas-of-swirls/page.md.

PER CLAIM
 A (5a)  identity, energy law, decay rate: sound with limits. "Forced", "all swirling motion is carried momentum" as a physical finding, "stirrers have no store": unsound.
 B (5b)  exact statements sound; "mostly e on e" and the filled-share reading: unsound as worded.
 C (5c)  paper reading and short-time argument: sound with limits; "crowded leads to version 2's pairs" and "its fault is ours too": unsound.
 D (5d)  sound with limits, as a conditional about a law that has not been written.
 E       the choice list does not cover 5a to 5d.

FINDINGS (most serious first)

1. [decides, A] page:61-67. "The split by origin is forced" is false. The split depends on which linear operator, frozen at the whole velocity v = U+u, is said to carry the parts. The page takes f_t + v.grad f + grad p - nu lap f. But v also solves, exactly,
      a_t + v.grad a + (grad v)^T a = -grad q + nu lap a + G,
   because (grad v)^T v = grad |v|^2/2 goes into q (the impulse, or Weber, form). Splitting a into "from the drive" and "from the start" is as exact, needs no size or time, keeps a = 0 at walls, and has
      d/dt int |a|^2/2 = - int a_i a_j S_ij - nu int |grad a|^2,
   which has no sign. The curl of a obeys the induction equation, so it can grow as a dynamo field does. Another exact split, with U(y): give each part its own s.grad U (s_t + (U+u).grad s + s.grad U = ..., c forced by div<uu> only). Then s has the source -int s_x s_y U', so the decay argument fails for it (by hand; this one I did not run, and I do not claim how large its s stays).
   My run (periodic box, ABC force, 24^3, nu = 1/24, RK2 dt 0.05, screen-grade, one resolution), same v in both splits:
      t            0       20       40       60       80      100     107.7
      E page s   .122    1.9e-5   7.7e-7   1.3e-7   2.2e-8   4.0e-9   2.1e-9
      E Weber "from start"  1.62  .181  .047  .048  .060  .243  .548  (rising)
      |start + drive - v| <= 1.3e-14 throughout; E(v) stays between 0.8 and 1.6.
   So "what was there at the start is gone" is a property of the chosen operator, not of the fluid.

2. [decides, A] page:67. "Stirrers have no store of their own that could make them a gas" does not follow even with the page's split. In a lasting state c = u, and c's equation is u's own fluctuation equation. Its source -u.grad U = -v U' (streamwise) is made by the v of c itself. v and w of c get no momentum source except through pressure. The identity says nothing on whether swirls are independent, sparse, or meet: a driven gas with losses is still a gas. It also does not answer the question section 5 set (can v,w "stirrers" be split from carried u); it splits initial from produced motion.

3. [limits, A] page:67. "A finite box with the plane average of s zero" is the wrong condition. The plane average of s is not kept zero (d<s_x>/dt = -d<u_y s_x>/dy + nu d2<s_x>/dy2). What is kept, with periodic pressure, is the box average, and zero box average suffices. Without walls the rate is set by the box lengths, not by 2h. Also needed and unsaid: x,z periodic or statistically uniform, no inflow, smooth solutions. c and s separately have means (<c> = -<s>), so neither is a fluctuation by itself. The rate itself is right: lowest Dirichlet eigenvalue (pi/2h)^2 gives exp(-pi^2 nu t/2h^2). As a bound the time is (2/pi^2) Re_tau h/u_tau: 36 at Re_tau 180, about 1050 at 5200. Sum check: adding the two equations gives the exact fluctuation equation.

4. [decides, C] page:76. "so crowded leads to version 2's pairs". Bouchaud et al. say MCA and DIA are names of one one-loop self-consistent scheme (read: introduction). That two fields use the same uncontrolled closure does not show that crowding leads to it, and Janssen and Reichman's point is that it can be put off. Version 2's set-aside form (theory book section 4: exact linear motion, pressure forgetting, a cap) is not DIA.
   "Its known fault is ours too": the liquid fault (arrest at filling 0.566 that simulations don't show; paper confirms) comes from factorizing pairs. The record's case (theory book section 4) is that the CAP can keep a motion alive, in a made-up stirred box, "Between walls: open", with no statement that the true memory there ends. Different cause, not shown to be the same fault.

5. [limits, C] page:78. The hand argument holds for the second derivative at age zero. A closed group carried by a frozen uniform V has product exp(-iV.(sum k)t) = 1. A ladder whose group clock is built from each member's own squares gives C''(0) = -<(V.k_i)^2> summed, not zero, and terms further up the ladder enter only at higher derivatives, so depth cannot mend it. For Gaussian V the diagonal ladder sums to exp(-sigma^2 sum k_i^2 t^2/2). Limits:
   - It holds for an Eulerian ladder, waves read at fixed places. It says nothing against a diagonal ladder read on paths or in a frame moving with the fluid, or one where the ride is taken out first. "That last cut is not allowed for swirls" is too broad.
   - Janssen and Reichman's Omega_n^2 itself is the sum of single-member squares (eq. 3), right for independent thermal velocities.
   - It compares a model ride with their form; no swirl version of their ladder is written.

6. [limits, C] page:77, 79. Paper (arXiv 1507.01947) read: "free of any fitting or rescaling parameters", "no small parameter exists in our approach", diagonal correlators only, fours then sixes: all confirmed. But:
   - The kernel is squared couplings times higher correlators, and those can be negative (their Fig. 2 discussion), so it is not a sum of squares in the sense of being nonnegative.
   - "Does better": quasi-hard spheres, up to moderate supercooling; at filling 0.57 the higher steps head toward relaxation slightly too fast.
   - Static averages are partly given (S(k)) and partly approximated (Gaussian, convolution), which the page omits.
   "Not new for us: our own ladder with cross terms": push/rungs/page.md is a ladder of equal-time Hermite averages, not of memories, and is labelled HINT, unjudged. Its "out of reach between walls" does not carry to a memory ladder.

7. [limits, B] page:73. "a filled share of 2 or more" is Hill's vortex, one strength, random directions, the ball counted as filling, with the WHOLE field a Poisson superposition. By statement 1 that is excluded where F(u)<3 (about 0.01 to 0.2 of the height), which overlaps the range the v figure is quoted for (0.05 to 0.5). No separate family of "swirls that carry v" is defined. Random-direction Hill vortices also give all three components one flatness, which the figure does not. Arithmetic: 1.945/(F-3) >= 1.94 for F <= 4, confirmed. Other shapes give other numbers.

8. [limits, B] page:70-72. "The way back is swirl on swirl only" is exact. "Mostly e on e" has no estimate or measurement behind it: v-v and v-e terms also act. Exact and confirmed by hand: with d/dx = 0, v and w obey closed two-dimensional equations, so e gives them nothing and they decay. More generally the e-e product on v carries (k.e_p)(p.e_k) and vanishes for any two parallel horizontal waves. So at least one member of the pair must vary along the stream; not necessarily both. Marks 1 and 2 are demands on a gas, not evidence against one. "What follows later isn't" fixed by pair averages is not shown in this page (nor checked by me).

9. [limits, D] page:85. Positivity: if f obeys a gain-minus-loss law with nonnegative meeting rates, partners independent before meeting, and each meeting maps incoming to outgoing states, then f stays nonnegative and the Poisson field built from it has nonnegative pair averages. That is the standard Boltzmann property; I checked it by hand. It assumes, unsaid: independence of incoming partners; a rate (no cross-section exists for overlapping 1/r^3 fields); meetings that begin and end; binary; one out per one in (no birth, death, splitting, merging); a cut of the joint two-swirl field into two outgoing swirls, which the equations don't give (the page's section 2). "Weak on each other" (continuous small action) and "turns incoming into outgoing" (finite map) are different objects, and nothing is written for either. No energy conservation is claimed or shown.

10. [limits, D] page:85. "Counted without regard to place" covers only unbounded flow with uniform mean gradient. Between walls what happens to a swirl depends on its height, so a ride that moves it does change f's future. Blindness to a uniform ride holds because place has been removed by construction. The "possible field" f stays is a strangers' field, which statement 1 says has F >= 3; so it cannot be u where the cited simulation has F(u) < 3. The page raises the cut in item (3) but the First look does not carry this limit.

11. [limits, E] page:89 (rule 11). The list covers statements 1 to 4 only. Unlisted and forced by nothing:
   5a: the form of the equations used to define carrying (finding 1); the whole velocity as carrier; s(0)=u(0), c(0)=0; where s.grad U and div<uu> go.
   5b: v as stirrer and y as its direction; "mostly e on e"; Hill's shape and strength for v; one wall-modelled simulation.
   5c: identifying the liquid diagonal cut with "own squares" in an Eulerian swirl ladder; frozen uniform ride as the test.
   5d: law of single swirls without place; independence of partners; binary complete meetings with one outcome each; meeting rate; "weak on each other"; the shapes f lives on.

12. [minor] No committed check script covers 5a to 5d (rule 1 / mode step 1). Section 6 has no lab book entry for them (AGENTS.md working rules). Page:57-58 says "If the split is forced ... If not ...": 5d follows neither branch and gives its own reason (page:82).

SAFEST WORDINGS
 A. "Between still walls, periodic or uniform along them, u can be written exactly as c + s, where s is the initial stirring carried by the whole flow as plain momentum with its own pressure and viscosity, and c is what the mean momentum terms produce under the same carrying. int s^2 falls at least as fast as exp(-pi^2 nu t/2h^2), so for this split u = c at long times. Other exact splits by origin need not have this property. It gives no information on whether swirls form a gas."
 B. "For plain shear the linear equation for v does not involve e; e acts on v only through nonlinear terms; motion uniform along the stream gives v nothing through e. If the whole field were a Poisson gas of equal Hill vortices in random directions, a flatness of 3 to 4 would need a ball filling of at least 1.9."
 C. "Janssen and Reichman delay the factorization of mode-coupling theory, which has the same form as the direct interaction approximation, keeping diagonal correlators. In an Eulerian ladder, keeping only each member's own squares makes a closed trio carried by a uniform random velocity lose memory from age zero, at any depth."
 D. "A hint: a gain-minus-loss law for independent single swirls in unbounded uniformly sheared flow would keep its distribution nonnegative and be unaffected by a pure translation. No such law has been derived, and its strangers' field cannot describe u where F(u)<3."

WHAT THE RESULT MAY CLAIM: the four wordings above.
WHAT IT MAY NOT CLAIM: that the split by origin is forced or that any split by origin gives nothing; that stirrers cannot be a gas because of 5a; that crowding leads to version 2's pairs; that version 2's memory fault is the glass fault; that no diagonal ladder of any kind can serve swirls; that swirls carrying v have been shown crowded; that 5d meets the ride or positivity demands for any wall flow or for any written law.

MY CHECKS
 Run for finding 1 (numpy FFT, 2/3 dealiasing, Leray projection, integrating factor for viscosity): v_t = P[-v.grad v] + nu lap v + G, G = nu*ABC; s_t = P[-v.grad s] + nu lap s, s(0) = u0 (random, solenoidal, small-scale damped); a_t = P[-v.grad a - (grad_i v_j) a_j] + nu lap a (+G for the drive part), a_start(0) = v(0), a_drive(0) = 0; E = mean |.|^2/2. About 52 s, one process. Finding 5 by hand. Finding 8 by hand. Finding 3 by hand. Papers fetched from arXiv and read with pdftotext: 1507.01947 main text; cond-mat/9511042 abstract and introduction.

NOT CHECKED: a second resolution or a walled version of the run in finding 1 (the no-sign energy law does not need it); the third time derivative behind 5b's second mark; Janssen and Reichman's supplement; the rungs programs; the LES figure again (taken from the page and the earlier judge report); statements 1 to 4 again. No sealed, scores or closed file opened; repository not changed.
