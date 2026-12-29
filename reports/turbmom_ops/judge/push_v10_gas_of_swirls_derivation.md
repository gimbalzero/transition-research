JUDGE REPORT  mode=DERIVATION  item=v10 gas of swirls, statements 1 to 4  commit=036f183337cb4c850d45389aa9d550fcea206b14
Judge: Sigrun
VERDICT: UNSOUND (as a whole page; the mathematics under statements 1, 2, 3 and Section 4 holds with limits, several conclusions drawn from it do not)
One sentence: the identities are right, but the consequence of statement 2, the headline of statement 4, one stated limit of statement 1, the "Together" paragraph and the "trap" in Section 4 say more than, or other than, what follows.

Paths are relative to reports/turbmom_ops/push/v10-gas-of-swirls/.

PER CLAIM
 A (Section 2)           sound with limits
 B (statement 1)         theorem sound, 1.94 confirmed; limits list wrong in one item and incomplete
 C (use of measurement)  sound with limits
 D (statement 2)         identity sound; consequence unsound
 E (statement 3)         textbook use sound with limits; conclusion overstated
 F (statement 4)         algebra sound as an assumed scaling; headline unsound
 G ("Together")          unsound as worded
 H (Section 4)           law sound with limits; "trap" unsound as a general statement

FINDINGS (most serious first)

 1. [decides, D] page.md:42-43. The identity holds (my check: exact cumulant contraction on a 4-mode quadratic system with linear part, six kinds of swirl; the two-swirl part of d2R is unchanged to 3e-12 when the gas is cut into 4 or 100 times as many weaker swirls with the same R, while the one-swirl part changes). The consequence "a law for weak or brief meetings is version 2's pair exchange with free flight as its memory" does not follow:
    - It is one derivative (second) at one instant, from a sudden Poisson start. It says nothing on settled states, and by statement 1 the settled u field is not Poisson.
    - At that order the two-swirl part equals that of a Gaussian start with the same R. Every closure that is exact there agrees, so it cannot identify which object a law is.
    - "Weak" is not "brief". A weak but long meeting of two swirls whose action on themselves is not weak needs each swirl's response about itself over the whole encounter. That depends on the swirl's shape, not on pair averages. From the third derivative on, products of a two-swirl second moment with a one-swirl third or higher moment enter.
    - Version 2's memory is not free flight (theory book section 4: linear motion on the mean, pressure forgetting, cap).
    - "If a swirl alone rides steadily" does not hold in a mean shear (page's own Section 4).
    So the brief's stop line is not shown to be met.

 2. [decides, G] page.md:52, 70; status line 2.
    - "out for the swirls that carry the streamwise velocity": the theorem is about the whole fluctuation field. No separate set of u-carrying swirls is defined; a Poisson gas plus a dependent response is untouched.
    - "its weak form is version 2 again": rests on finding 1.
    - "It isn't excluded for v and w": statement 1 cannot exclude where F>3, but the page's own estimate bears on it. The cited figure has F about 3.4 (spanwise) and 3.4-3.7 (vertical); with Hill's C = 1.94 that needs a filled share of 4.9 to 2.8 (flatness.log.txt:10: excess 0.5 needs 3.9). That is crowded, not the sparse gas Section 1 says an encounter law needs. Shape-dependent, but the page omits it while offering v,w as "perhaps a gas" (page.md:58).

 3. [decides, F] page.md:48-50. f ~ (a/c) S l/v. So f is small when (a/c) S l/v is small; "isn't sparse unless swirls turn fast compared with the shear" drops a/c, and the next paragraph itself says large c could make f small. Unlisted assumptions that carry the result:
    - All loss is by meetings, one order-one loss per meeting. Section 2 says meetings keep energy, so a sink is assumed. Viscous and one-swirl losses (linear in f) would change the balance.
    - Relative speed of swirls is v, not shear times their separation.
    - Binary meetings, one size, one speed, a independent of f and S.
    - "Production is loss" giving S l/v of order one has no source; l is the swirl size, which is not known.
    For u, statement 4 adds nothing: F<3 already excludes the gas at any f.

 4. [limits, B] page.md:38. "A fixed number per area ... can give F<3" as a limit beside independent places is wrong in any large domain. For N independent, uniformly placed swirls with random directions, exactly: F = 3 + C/f - 3/N (from E S^4 = N E X^4 + 3N(N-1)(E X^2)^2). The correction vanishes as N grows. For Hill's vortex F<3 needs a box below 6.46 (radius units) against a swirl volume of 4.19, about 1.5 swirls. One fixed swirl per cell would be a correlation, which is the "avoid each other" item.

 5. [limits, B] page.md:33-38, 64. The hypothesis is stronger than "strangers" in kinetic theory: it asks that all swirls at one instant be independent, whereas a Boltzmann law assumes it only for partners about to meet. The theorem rules out the instantaneous Poisson superposition, not every encounter law with independent incoming partners. (For a dilute gas with correlations of order f the excess C/f still dominates; my order estimate, not a proof.) Also needed and not said: all of u is the sum of the swirls, each with its complete field. Shapes, sizes and strengths are independent between swirls.

 6. [limits, B] page.md:39. 1.94 is confirmed: my own program (analytic integrals) gives C = 2674/1375 = 1.944727. The committed script rerun gives a byte-identical log (15 s). It holds for Hill's vortex, equal strengths, with "filled share" the ball of vorticity. Spread of strengths multiplies the excess by E s^4/(E s^2)^2. For other shapes C depends on what is counted as the swirl's volume, so "a share of 0.1 would give 22" is Hill's number only. The script is .py.txt, outside tools/verify_logs.py (research rule 7).

 7. [limits, B/record] page.md:7. "No earlier use of flatness as a test of strangers was found" must not be read as novelty. Woodcock & Marusic 2015 (doi 10.1063/1.4905301) extended Campbell's theorem to all moments of randomly placed wall eddies. de Silva, Woodcock, Hutchins & Marusic 2016 (doi 10.1103/PhysRevFluids.1.022401) keep eddies apart to get better agreement, "in particular for the flatness (kurtosis) of the streamwise velocity fluctuations". Abstracts read (Crossref, OpenAlex), full texts not. The first is already named in our record (ideas/scout_2026-12-13.md:50).

 8. [limits, H] page.md:55. "Trap for others: one swirl in shear has no closed law for a few numbers" is a general negative without an argument, and false as worded: the Kida (1981) elliptic vortex patch in uniform shear keeps its shape family and obeys closed equations (in 2D the mean vorticity is not bent; reference confirmed by title and abstract of related work, equations not re-derived). And with zero mean vorticity (pure strain) dP/dt = -E P holds for all time, nonlinear, since the vorticity stays localised, so "it isn't a law of flight" needs a mean vorticity that gets bent. Shukhman & Levinski show the failure for a small-amplitude disturbance in one linear shear, not for any set of numbers.

 9. [limits, E] page.md:45-46. For a Poisson field the Levy measure of the whole field law is unique: sound. But:
    - "only through how far it is from Gaussian" means the full law of the field, not flatness or "spikiness" as one unknown: F - 3 mixes number, shape and strength spread.
    - The number may be infinite.
    - "Cut finer" means more and weaker, not smaller.
    - "A law that takes the number from a chosen piece has put a size in" holds at most for gas-of-strangers laws, which statement 1 says u is not. Pieces fixed by the dynamics rather than chosen are not addressed by the theorem.

10. [limits, C] page.md:40. Source arXiv 1405.0950 read, figure 4 viewed. The three quoted phrases stand, in that meaning.
    - "between 3 and 4" is for 0.05 <= z/H <= 0.5 (the range is dropped).
    - u is sub-Gaussian over part of the height only: F about 2.7-2.9 for z/H about 0.01-0.2, above 3 next to the wall (about 3.3) and near the top. One height with F<3 suffices for the theorem.
    - These are resolved velocities of a wall-modelled rough-wall LES. A filtered Poisson field also has F>=3, so the filter is no loophole; the model's fidelity is. The paper reports agreement with experiments for the u moments.
    - Jimenez 1998: abstract confirms "slightly sub-Gaussian" in a model of homogeneous turbulence; an argument, not a measurement.

11. [limits, A] page.md:23-30. I re-derived it from the vorticity equation: the left and right sides are correct, each right-hand term is curl(u_b x w_a) so pieces stay solenoidal, and the sum gives the fluctuation equation. Limits:
    - Which swirl "carries and stretches" which is an assignment: any redistribution summing to zero over the pieces also adds up. So is how the subtracted mean is shared among pieces.
    - At walls nothing is said on how each piece keeps no slip.
    - Pressure is inside u_a (mean-flow part) as well as u_b.
    - 1/r^3 needs a compact piece; with mean vorticity it does not stay compact.
    - "Energy and momentum are kept by the sum" is true of the meeting terms only, not of the equation (the mean flow feeds, viscosity drains).
    No committed script checks Section 2.

12. [limits, H] page.md:55. The law is confirmed by hand. For U = (E+Q)x: the mean-advection terms give -E P + W x P/2; W.grad u over a sphere gives a surface term -W x P/6 and, from the sphere integral of u = 2P/3, -W x P/3. Sum: -E P. Nonlinear and viscous terms give zero for compact vorticity. Conditions: unbounded fluid, uniform mean gradient, compact disturbance vorticity at that instant, sphere (the result depends on it; listed). "Growth at 45 degrees" depends on convention: P grows along the compressive axis of E; 45 degrees is then the loop's plane. The description of Shukhman & Levinski (slower, flatter; co-written by Levinski) stands.

13. [minor, rule 11] Choices not listed at page.md:64:
    - the cut and the assignment of the pair term and mean (finding 11);
    - independence at one instant of all swirls, unlimited number, independent strengths;
    - flatness at one point as the test;
    - the sudden Poisson start and the second derivative as "a brief meeting";
    - all of statement 4's modelling (finding 3);
    - one equal strength, random direction, ball as filled share;
    - an LES as the evidence.

14. [minor] page.md:70, 73. "it isn't small for swirls that carry u" is muddled: sub-Gaussian means no share at all. "One number, the flatness, tells strangers from swirls that know of each other" is false one way round: F<3 excludes strangers; F>=3 says nothing (correlated swirls can have it).

15. [minor, outside A-H] page.md:58. "u ... can't exceed the range of U at hand" and the identification of the Section 4 wake with that carried momentum are unsupported (pressure changes streamwise momentum; bounded would not imply sub-Gaussian). Labelled Hint.

16. [minor] Section 1 quotes checked: 2401.17229 ("single free relaxation time"), 2512.06433 (6/7, "based on the fluctuation-dissipation theorem"), cond-mat/0107219 ("no free parameter in our theory except the coarse-graining mesh"), physics/0212101. All stand.

WHAT THE RESULT MAY CLAIM (safest wordings)
 A. "For any split of the fluctuation into solenoidal pieces, the equations can be written with each interaction term involving two pieces; the split, and which piece is said to act on which, are not given by the equations."
 B. "A velocity field that is wholly a superposition of statistically independent, Poisson-placed velocity fields (any shapes) has F >= 3 for every component at every point. For Hill vortices of equal strength in random directions F - 3 = 1.94/(ball filling)."
 C. "In the cited wall-modelled LES the resolved streamwise velocity has F<3 over part of the height, so there the fluctuation field is not such a superposition."
 D. "From a sudden Poisson start, the part of d2R/dt2 involving two swirls depends on pair averages (and the mean flow) only, and equals that of a Gaussian start."
 E. "If a field is a Poisson superposition, the law of the whole field fixes the intensity of swirl fields (apart from empty ones); thinning strengths while raising numbers at fixed pair averages tends to a Gaussian field."
 F. "In a one-size, one-speed estimate that assumes all loss is by binary meetings, f ~ (a/c) S l/v, with a and c unknown."
 G. "The wall flow's whole fluctuation field is not an instantaneous Poisson superposition where F(u)<3. Whether a gas of swirls plus a dependent part, or a gas with correlations, can describe it is open."
 H. "In an unbounded uniform mean gradient, a compact disturbance's impulse over a sphere obeys dP/dt = -E P at that instant; with mean vorticity this does not continue as a closed law for P."

WHAT IT MAY NOT CLAIM
 That version 2's equation is what weak or brief swirl meetings give, or that the brief's stop line is met. That a gas is excluded for "the swirls carrying u" or remains a live sparse gas for v,w. That a gas cannot be sparse in shear. That a fixed number of independent swirls evades statement 1 in a large flow. That the flatness test is new. That no swirl in shear has a closed law for a few numbers.

NOT CHECKED
 Full texts of Woodcock & Marusic and de Silva et al.; the Kida equations. Jimenez 1998 beyond the abstract. Bouchet et al. 1305.0877, Deng & Hani, Chen 2004 JFM, the soliton-gas row, and the two scout pages and the "words searched" claim in Section 1. Shukhman & Levinski's exact solution (read in part, not re-derived). Flatness of u against an independent DNS or experiment. The page's "I had this by hand before finding it in print" (not checkable). Files listed as closed were not opened. Nothing in the repository was changed (git status clean).

MY COMPUTATIONS (run in a scratch directory, since removed)
 (a) Hill, exact integrals (sympy). Inside, lab frame: u = (U/2)[(5-6r^2)e + 3(e.x)x]; outside: dipole (3(e.n)n-e)/(2r^3). |u|^2 averaged over direction gives 1/3 and 1/5 for <u_x^2>, <u_x^4>. I2 = 20 pi/21; C = (4 pi/3) I4/I2^2 = 2674/1375.
 (b) Statement 2: du/dt = L u + B(u,u) - <B>, 4 modes, u = sum_k (K_k - l_k) v_k with K_k independent Poisson(l_k). Moments: R = k2, M3 = k3, M4 = k4 + the three RR pairings (k_n = sum l v^n). d2R assembled exactly; "two-swirl part" = result with RR minus result without; repeated with v/sqrt(m), m l for m = 4, 100.
 (c) flatness.py.txt copied and rerun unchanged: output identical to flatness.log.txt.
