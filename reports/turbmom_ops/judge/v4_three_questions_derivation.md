JUDGE REPORT  mode=DERIVATION  item=v4 three questions  commit=919d61742e01d8b06427ef2f451bd895f3aa4f71   (Asvor)
VERDICT: UNSOUND as a set. Claim 1 SOUND WITH LIMITS; 2 UNSOUND (its conclusion is false under the momentum flux that the mixing itself requires); 3 algebra SOUND, conclusion overstated; 4 arithmetic SOUND, conclusion not shown; 5 false in "each".
Paths below are under reports/turbmom_ops/push/v4-mean-and-swirls/ unless given. Own computation c.py is described at the end.

FINDINGS (most serious first)

1. [decides, claim 2] "The rule treats both alike and the mean flow stays symmetric" is false, or rests on an unstated choice. round/three_questions.md:19 goes from "the freed energy is even in Omega" to a symmetric mean. The energy sets a ball's strength (seeds/halldis.md:78). The mean is set by the flux, "the sum over balls containing it", which the page never writes. If a ball mixes M = u - 2 Omega y, its mean momentum changes by (<U> + 2 Omega (y - ybar)) - U, and the mean equation (no mean cross flow) then fixes the flux that does this. For uniform shear it is (S - 2 Omega)(l^2/4 - y^2)/2, which is not even in Omega.
   Computed, l=1, Omega=.2: energy .03501 at both walls; flux at slab centre .0750 for S=+1 and -.1750 for S=-1. For a symmetric curved U = 1-y^2 the summed flux at +y and -y does not pair up (sum -.28 at .3, -.63 at .6; about 0 at Omega=0), so a symmetric mean is not a solution. So the flux breaks the evenness where the strength does not.
   The claim holds only if a ball's flux depends on U alone (down the gradient of U) while the energy is taken from mixing M. Then the ball does not carry what it mixes. Neither reading is in the seed: exam/ingrun.md:48 says the flux is unstated, and across.md's test "if no forced way of counting breaks the evenness" is met the other way. "4.C with whole mixing is dead as a form", and with it "balls and stamp", does not follow.

2. [limits, claim 2] What does survive. Freed energy = (Var U - 4 Omega^2 Var y)/2 per unit volume, even in Omega for any profile and any shape (stronger than the page's slab). So a ball is equally strong, and equally present, on the side where the exact x-uniform linear equations grow and on the side where they do not. That is a mismatch of strength only. Further limits:
   (a) "Against the exact linear equations" shows that they lack the reflection Omega -> -Omega at fixed shear; it does not by itself prove that a turbulent mean is asymmetric, and laminar rotating channel flow is symmetric.
   (b) The seed says "mixing the mean momentum", not u - 2 Omega y. Read literally it has no Omega at all (exam/dagrun.md, 4.C D2). The record must say which reading is judged.
   (c) Keeping u - 2 Omega y on a path assumes no pressure gradient along the stream. A ball is not uniform along the stream, so this is claim P again, which claim 1 says must be declared.
   (d) "A share that nothing forces" is asserted, not shown.
   (e) The exchange result -2 Omega (2 Omega - S) d^2 is correct.

3. [decides for the wording, claim 3] "Exactly neutral is dropped where swirls push each other" goes beyond the algebra. Real swirls push each other with memory, which the page says it does not cover. With memory, a neutral mode can be pushed and keep bounded energy if the push has no power at the mode frequency: dz/dt = dg/dt gives z = g - g(0) (computed: max |z| 3.0 over t = 2000). So the drop applies to descriptions with a memoryless push only, not to flows.

4. [decides for the wording, claim 3] The split of swirl-on-swirl into drag and push is not fixed by the equations, and the page does not list this choice. With R invertible, D' = D + F R^-1/2 gives (L+D')R + R(L+D')^H = 0 exactly: the same R, no push, every mode neutral (computed: residual 3e-15, real parts 3e-15). The statement is therefore about one closure's split, where F is a separate non-negative white push and D is what remains. It is not about mean flow plus "the others' drag" as such.

5. [limits, claim 3] Completeness of the push argument.
   - The identity is correct (re-derived and run). But "pushed" must mean z^H F z > 0 on that left mode. "Exactly neutral means: no push" must read "no push on that mode's adjoint direction"; other modes may be pushed, so an edge is not excluded where the neutral direction is unpushed.
   - "On a full set of waves ... no class is spared" also needs the feeding waves p and q to carry energy and the coupling projected on z not to vanish identically. Neither is shown, and the program does not check this step.
   - "Unless the others are absent: motion uniform along the stream alone" is wrong as written. Cross-stream pairs among x-uniform motions still push each other. Such motion has no push in steady state because it dies, which is a different reason.
   - Not covered and not all said: time-dependent L (the breathing-mean wording of the edge; the proof is for a constant operator); unsteady push; infinite systems, where damping can tend to zero along a continuum of waves; defective or continuous spectra.

6. [limits, claim 3] Relation to judged work. judge/round_4_exclusions_derivation.md B(i) is the case F = 0 (neutral modes needed). Claim 3 is its converse for F >= 0, the textbook Lyapunov identity. It goes beyond B(i) only to steady constant-operator closures with a source, which B point 3 did not reach. It adds no statement about real turbulence.

7. [decides for the wording, claim 4] sigma = kappa y+ - 1 is correct arithmetic for total stress 1 (19, 39, 399 at y+ = 50, 100, 1000, kappa = .4 taken from measurement). "One cell size at each height with sigma fixed by shape can't carry a wall layer at high speed" needs an upper bound on sigma over every shape and branch the heights may use. None is shown; ".2 to 8" is one branch at one beta (round/prior_art/arrays.md item 4).
   Shape may vary with height, and in the published construction it does: sigma -> sigma0 beta / Theta_Y with Theta_Y = 1/(Y - Y0) (arrays.md item 2), so sigma = Y/Y0 - 1 grows linearly, the required form. It falls short through the range of validity of the isolated cell (sigma <= .66) and a small kappa, not through fixed shape. Several cells in one height (superposed sizes or packing) would also add to sigma; "one size at each height" excludes this by assumption. The source paper was not read by me.

8. [limits, claim 1] The numbers are right: re-derived 2/3, 4/15, ratio 2/5, and the script reproduces its log. "Exact at the first instant" needs:
   (a) isotropy of the whole state, third moments included, not only of the pair averages (this is what removes swirl-on-swirl and viscosity);
   (b) homogeneous unbounded flow, with no rotation and no forcing anisotropy;
   (c) a dye with no fluctuation at the start. This is unstated and it changes the number: a dye that starts equal to u' gives 4/5 and ratio 1/3 (computed). P still fails.
   The card states claim P for wall flows and their homecoming routes (round/cards/stamp.md), though it also extends the stamp to homogeneous shear with initial values. So the counterexample refutes P as a general identity, not the card's steady wall prediction. It bears only on ideas that define an unsteady answer.

9. [limits, claim 1] It is not new to this repository: (4/15) is recorded as an exact limit at first_principles/lineC_blind_battery/LOOPC2_FREEZE.md:72 (K4b). It is absent from theory_book/README.md section 2.

10. [decides for the wording, claim 5] "Each idea tried to fix the mean flow without saying in full what swirls do to one another or what pressure does." The census keeps all of swirl on swirl (round/across.md fault B) and failed on selection. Only stamp, balls and edge were asked here, and finding 1 removes the balls result. "Each comes back to it" is not shown.

11. [minor] tools/verify_logs.py skips the script ("no .log": the log is .log.txt in another folder), so the CI way of replaying does not cover it. I ran it and diffed: identical. Its claim-2 line only integrates the formula just derived; it computes no flux and no channel. Its claim-3 line checks the identity only.

SAFE WORDING
1. "In homogeneous isotropic turbulence with no rotation, suddenly sheared, -<uv> starts to grow at 4/15 k S, and the flux of a passive scalar that starts uniform on planes, with the same mean gradient, at 2/3 k S. So momentum's flux is not a dye's in general. Nothing is shown for steady wall flow." Limits: first instant only; known exact result. Status: claim P as a universal identity, dead; stamp card claim P for wall flows, parked (untested); 4/15 may be used as an exact demand on rules that are defined for a suddenly sheared state, and only there.
2. "The energy freed by wholly mixing u - 2 Omega y inside any shape is even in Omega, so a ball strength set by it cannot tell the unstable side from the stable one. The momentum flux of the same mixing is not even in Omega. Whether 4.C leaves a rotating channel symmetric depends on a flux the seed does not define." Status: 4.C parked. Not dead as a form on this argument.
3. "In a steady closure with a constant linear drag and a separate white push F >= 0, a mode with z^H F z > 0 is strictly damped, so an exactly neutral mode must be unpushed." Status: in such closures with push on every mode, "exactly neutral" is excluded. For flows, and for push with memory, parked and untouched respectively. The edge idea is parked; "push is small" is a claim to be derived.
4. "With constant total stress and slope 1/(kappa y+), an array whose stress is sigma times the viscous stress needs sigma = kappa y+ - 1. A sigma that is the same at all heights cannot do this. The published self-similar array has a growing sigma only over a short range." Status: parked, not dead.
5. "The ideas asked by hand leave pressure or swirl-on-swirl partly unstated; this is not shown for every idea." Status: a remark, no record status.

WHAT THE RESULT MAY NOT CLAIM
That 4.C or "balls and stamp" is dead or stopped as a form; that whole mixing leaves a rotating channel symmetric; that no swirl pushed by others can be neutral; that no array of one size per height can carry a wall layer; that each version 4 idea fails for the same reason; that claim P is refuted for steady wall flow.

NOT CHECKED
The array paper and Hall 2018 (only the committed summary read); other prior-art pages; the edge's and stamp's own computations; whether 4.C with the conserving flux gets the rotating channel's sides the right way round or passes anything else; any coupling coefficient for wall-bounded triads. No benchmark row run and no listed closed file opened. One recursive search of *.md under reports/turbmom_ops for "4/15" and "rapid distortion" was run; the lines shown came from none of the listed closed paths. Nothing edited in the worktree. My directory asvor_work was removed.

c.py (numpy, seconds): Monte-Carlo average over wave directions for the two dye starts; slab of width 1, U = S y, change of U from whole mixing of M, flux by integrating it in y; the same summed over slabs of width .5 in -1<y<1 for U = 1 - y^2, weight sqrt(2 x energy); random 5x5 Lyapunov solve with A' = A + F R^-1/2; z = g - g(0) with g = cos 1.3t + sin 2.9t; kappa y+ - 1.
