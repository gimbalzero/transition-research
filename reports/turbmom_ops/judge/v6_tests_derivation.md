JUDGE REPORT  mode=DERIVATION  item=v6 one-line tests  commit=72ae5bc253037d7969c3711592cf65cb12008670
VERDICT: UNSOUND (as a filter that nine teams may use to put forms out)
Tests 4, 9, 11 and, as worded, 3 and 6 would fail exact statements or sound forms; 12 and 14 are not tests of a form.

Paths: the page is reports/turbmom_ops/push/v6-one-particle/tests.md. My programs and logs are in /tmp/claude-0/s/546368170825/scratchpad/hallgerd_out/: fields.py (tests 2, 4, 10, 11), gauss.py (test 9, t=0), order_t.py (test 9, first order; sudden shear). Seconds each.
Marks [decides] [limits] [minor].

FINDINGS, most serious first

1. [decides] Test 4 is a true identity about the exact flow but not a test of a closure for visited states (line 12).
 Exact: the part of the pressure quadratic in the fluctuation (plus the mean-shear part with U turned) is the same for u' and -u' at one instant. It compares TWO states. A rule offered only for settled flow, or for flow developed from a given start, never claims the turned state (in settled flow that state would hand energy up), so it need not obey. The page's own T1 says a closure on few places has to claim which states are visited.
 What it would throw out: every slow return-to-isotropy or drag law (Rotta, Langevin, eddy damping of third averages). fields.py: turning one anisotropic field round leaves <u_i u_j> and <|grad u|^2> identical and reverses <p (d_i u_j + d_j u_i)> (-0.397, 0.093, 0.305 becomes +0.397, -0.093, -0.305). A push built from the even quantities cannot follow. Stock.md says a direction in time has to be put in; this row forbids putting it in the push.
 Also wrong: (a) with walls and viscosity the pressure holds a part linear in u (wall condition dp/dn = nu n.lap u), which changes sign; "pressure part only" does not remove it. (b) In a rotating frame the Coriolis pressure changes sign unless Omega is turned too (fields.py: rms change 1.95 of rms p; 0 with Omega turned). (c) "The push stays the same" omits that it is read at the turned velocity. (d) For a rule with memory, a turned history is not a flow history.
 Wording: "For a rule claimed to hold for every state of the fluid. Turn the fluctuating velocity round in every realisation at the same instant (and the mean velocity and the rotation, if the rule uses them); chances of every order turn with it; places, viscosity and the order of time don't. Then the part of the pressure push that isn't made by viscosity at walls obeys A_turned(-v,-w) = A(v,w). A rule offered only for states made by the flow's own history (settled, or grown from a stated start) need not obey this."

2. [decides] Test 9, "for one place without mean gradient 0 for every v", is false (line 17).
 gauss.py, homogeneous Gaussian divergence-free field on ten wave vectors, no mean gradient: with mirror-symmetric anisotropic spectrum the one-place <A_i u_j u_l> is 0; with helical anisotropic spectrum it reaches 686 (R^1.5 = 665). 8000 sampled fields give -686 +- 11 for the exact -686; all components within 2.2 standard errors. So the push at t=0 is a nonzero quadratic in v.
 Also missing: homogeneous (near walls or with uneven intensity it isn't 0); no rotation (round chances then feel Omega x v); pressure part only (viscosity gives a push linear in v).
 Degrees: "At first order in t the push on a pair has a cubic part" is right (the S1 audit) but one place has it too: order_t.py, isotropic Gaussian, inviscid, d/dt <(A.u)|u|^2> = -1.49 +- 0.12 (64 fields, speeds scaled to unit component variance), not 0. With viscosity, even degrees also appear at order t (by hand, pairs).
 Wording: "For rules meant to hold from any start; pressure part; homogeneous Gaussian start, no mean gradient, no rotation. At t = 0: one place, 0 for every v if the chances are round or mirror-symmetric (not in general); two places, a quadratic in (v,w) minus its mean, fixed by the pair averages at all separations, with a v-times-w part. Mean gradient or rotation add linear terms, viscosity adds linear terms. At first order in t the pressure push has cubic and linear parts, at one place and at two. Compute every degree."

3. [decides] Test 11 is false with the page's own A (lines 6, 19). Line 6 defines A as the RELATIVE push for pairs. Averaged over w that is <a(y)|u(x)=v> - <a(x)|u(x)=v>: not the one-place push, and it depends on r. fields.py: <(A(x+r)-A(x))_x u_x u_x(x)> = 0, -1.42, -1.57, -0.21 at r = 0, 2, 4, 8 grid steps.
 With the push at x it is exact (tower property), any flow, walls, viscosity, rotation, for the pressure part, the viscous part and the whole push.
 Wording: "Two places, rule gives the push at x (not the relative push): averaged over w with the rule's own chances, it is the one-place push at x, whatever the second place."

4. [decides] Test 3 (line 11): "A push that is the same for all fluid at a place gives 0" reads as an attack on a common pressure. In one realisation the exact pressure gradient IS the same for all fluid at a place. What is zero is <v d_y p> when the AVERAGE of d_y p given v does not depend on v. Missing conditions: fully developed (averages vary with y only), impermeable or steady uniformly blown walls, no fluctuating body force (stirring, buoyancy, magnetic) feeding v; a plane boundary layer is "steady plane flow" and has mean-convection terms. "> 0" needs turbulence (laminar 0 = 0). Units: it is the loss of <vv>/2. A rule giving only pressure and viscosity together cannot be tried.
 Wording: "Fully developed channel, no rotation or curvature, no fluctuating body force: integrated across, -<v d_y p'> = nu <|grad v|^2>, positive if there is wall-normal motion. A rule whose average d_y p given v doesn't depend on v gives 0."

5. [decides] Test 6 (line 14), "applies: always", lacks: no rotation (Coriolis pressure rates are of order Omega at any strength), no stratification or other linear waves, no stirring of fixed strength (the strength cannot then go to 0 by itself, and noise-over-variance rates grow). The wall pressure made by viscosity is linear and counts as viscous. A pressure "rate" eps/k is of viscous size in weak flow and would slip through "every rate that isn't viscous".
 Wording: "No mean gradient, rotation, stratification or stirring. Scale all velocities by a small factor at fixed sizes and viscosity: the push from carrying and pressure, other than wall pressure made by viscosity, divided by the speed, goes to zero at least as fast as the factor."

6. [decides] Test 12 (line 20) is a theorem about one construction, not a test. It also needs: drive not random (random stirring adds disorder), a most disordered state that exists, shear only over a mirror-symmetric set of waves. "No settled state of finite disorder" alone is no fault: the exact Liouville equation of the same finite set has dS/dt = -nu sum k^2 too (same divergence of the motion), so the truth has none either. The fault is only that followed averages which DO have a finite-disorder completion cannot be held. Move it out of the table.

7. [decides] Test 14 (line 22) has no pass or fail criterion and no exact statement. It comes from one unjudged card whose programs were not kept (round_3/cards/turning_couple.md). Viscosity or walls may end slow couples. It is a warning, not a test.

8. [limits] "A fast screen ... round_2/s1_t2.py.txt, checked by a judge ... Compute all degrees" (line 26). That program computes one degree (quadratic) at one order (t^2). The audit that checked it (judge/v6_s1_screen_audit.md) was NOT UPHELD exactly because it missed the cubic at order t, and controls failed for one spectrum. The page should not offer it as a screen of all degrees.

9. [limits] Test 1 (line 9). Exact. The condition "no mean gradient" is wrong: v.A is already the sum over directions, and in homogeneous flow <v.A> = 0 with any mean gradient and rotation. Walls or unevenness give -div<p'v>. Single components are not zero.
 Wording: "Pressure part. Averages the same everywhere (mean gradient and rotation allowed): <v.A> = 0, summed. Uneven: <v.A> = -div <p'v>, which integrates to zero between impermeable or uniformly blown walls." A sound rule fails only if it cannot separate pressure from viscosity; then it is "cannot be tried".

10. [limits] Test 2 (line 10). Exact for round, homogeneous, incompressible flow, any r, decaying or not; walls give no local form. It is too narrow: the trace <A.g> = 0 holds in ANY homogeneous flow, with shear or rotation (two lines: <u_i(x) d_i p(y)> = 0). Components are not zero there (fields.py: diag -0.84, 0.32, 0.52; trace 0). "With lopsided chances" should say chances the rule itself admits or produces (divergence ties met), not any made-up ones.
 Wording: "Homogeneous: sum over i of <A_i g_i> = 0. Round as well: every <A_i g_j> = 0. Try it on lopsided chances the rule allows."

11. [limits] Test 5 (line 13). Exact, pressure part only (viscosity does carry x-momentum). <d_x p'> = d_x <p'> = 0 holds in every flow, so "applies when averages the same along x" is about the MEAN part: there the mean pressure push along x is the imposed drive, the same at every y. Same for z. Wavy or rough walls break "same along x". One realisation need not obey it.
 Wording: "Pressure part, averaged over v at a place: the fluctuating part gives zero always; if averages don't vary along x, what is left is the imposed drive, the same at all y. No stress xy comes from pressure."

12. [limits] Test 7 (line 15). Not a consequence of the equations alone: it needs a flow with no random thing shared by far places (start, drive), and places actually far compared with the largest swirls (a channel only along x and z). Pressure leaves correlations that die as a power, not independence at finite distance. "Clock" must mean a RANDOM one; a single rate computed from averages correlates nothing. Rules that give no joint chances of far places are not tried.
 Wording: "Rules giving joint chances of far places, drive and start without a shared random part: as the places part, the chances become a product and remain so. One random event shared by all places fails."

13. [limits] Test 8 (line 16). Exact if the ride is the same steady velocity in every realisation and walls and stirring ride too. Not for a ride relative to fixed walls. Rotating frame: the mean drive must be changed with it. A ride that differs between realisations is another demand (pair closures that fail it are a known case); say it is not meant.

14. [minor] Test 10 (line 18). Exact in any flow, for any part of the push, since u(y) has no divergence and x, v are held: the direction is d/dy_j of <w_j a_i(x) | v>. Verified (residual 4e-16). A necessary condition on a rule that gives the push at x given (v,w), applied with chances that already obey div_y <w|v> = 0; not on a relative push. Passing shows little: a push depending on v alone passes. Title "every followed place": with n places, the divergence at each of the other places.

15. [minor] Test 13 (line 21). The stretch argument is right for a homogeneous box without walls (unbounded, or stretched by a whole number). Viscosity over speed is a length, but the stretch at fixed viscosity changes the push at the same chances, so it does not help. Applies to rules whose only inputs are one-place velocity chances and viscosity; a rule carrying loss or gradients passes by naming them. "Box" should say "no walls".

"PUTS THE FORM OUT, NOT THE CLAIM" (line 3)
Right only for a failure of an identity, on states and objects the form itself offers: 1, 2, 3, 5, 8, 10, 11, and 6, 7, 13 with the conditions above. For 4 and 9 it puts out only the claim of holding for every state or start, not a form for settled flow. 12 and 14 should put nothing out. A form that does not give the object (pressure alone, push at x, joint far chances) is "cannot be tried", not failed. Passing is not support.

EXACT TESTS OF THE SAME KIND THAT ARE MISSING
 a. Sudden mean gradient G = S + W on round chances: <A_i v_j> equals that of A = (3/5) S v + W v (rotation: W from Omega). For shear, d<uv>/dt = -(4/15) k S (order_t.py: -0.260 against -0.267, 64 fields).
 b. Places meeting: as y -> x, with w -> v as smooth flow requires, the two-place push goes over into the one-place push.
 c. Chances stay chances: the rule never makes a probability or a squared average negative.
 d. Turning or mirroring the axes, with mean gradient and rotation turned too, turns the push with them.
 e. The pressure push averaged over all v at a place is -grad of a mean pressure obeying lap <p> = -d_i d_j (U_i U_j + <u_i u_j>), with the wall condition.

WHAT THE PAGE MAY CLAIM: with the wordings above, rows 1, 2, 3, 5, 8, 10, 11 are exact quick checks; 6, 7, 13 are checks under stated conditions; 4 and 9 are exact for rules claiming every state or start.
WHAT IT MAY NOT CLAIM: that a settled-flow closure is out by 4 or 9; that 12 or 14 are tests; that the s1_t2 program screens all degrees; that the list is complete.

NOT CHECKED: prior literature ("most are textbook" not verified); test 14's tail numbers; the S1 audit's cubic shares (taken from its report); test 12's existence conditions beyond the step1b report; the two-place first-order degrees by number; t=0 rotation and viscosity terms by number (rotation term derived by hand); walls numerically. verify_logs.py not run: the item has no script of its own and the cited ones are .py.txt. No closed, scores or sealed file was opened. Nothing in the worktree was changed.
