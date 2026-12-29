JUDGE REPORT  mode=DERIVATION  item=v6 one-line tests, second edition  commit=448a2c73dee8b365814a041a62ab70bc18d22b21
VERDICT: UNSOUND as written. The desk may open only after changes C1 to C9 below are made.
Reason: rows 4, 5 and 12 assert things that exact fields violate, and part B binds settled-flow forms on states they never offer.

The page is reports/turbmom_ops/push/v6-one-particle/tests.md (33 lines). My program and log: own.py, own.log in /tmp/claude-0/s/546368170825/scratchpad/ulfhild_out/ (seconds). Marks [decides] [limits] [minor].

THE ROWS
 1  exact; one condition missing (limits)
 2  exact, complete
 3  exact for a steady state; "steady" missing (limits)
 4  false for the wall-normal part, and misleading (decides)
 5  false in a rotating frame for the whole push (decides)
 6  exact, complete
 7  exact, complete
 8  identity right; conditions incomplete, wrong part for settled forms
 9  holds at finite time in an unbounded flow; conditions incomplete (limits)
 10 not a test (limits)
 11 exact, fit for rules claiming every state
 12 two false statements (decides)

FINDINGS, most serious first

1. [decides] Row 12, "one place, 0 for every v if the chances are round or mirror-symmetric". A mirror is not enough. own.py: a homogeneous Gaussian divergence-free field with helicity density proportional to n1*n3 is unchanged under the mirror x3 -> -x3 (defect 0), has a non-negative spectrum and an isotropic one-place covariance, yet Cov(d_c p, u_a u_b) reaches 284 (0.36 in units of R^2). With no helicity it is 6e-14. So the one-place push is a nonzero quadratic in v. It also shows that round ONE-PLACE chances are not enough. What gives zero: the whole field's statistics round, or unchanged under inversion through a point. An exact push on this field fails the row.

2. [decides] Row 12, "Mean gradient, rotation and viscosity add linear terms", under "pressure part ... homogeneous". Viscosity is absent from the pressure equation without walls, so it adds nothing at t = 0. At first order in t, viscous decay keeps a Gaussian field Gaussian with a new spectrum, so what changes is the quadratic less its mean: an even-degree term, not a linear one (own.py: the quadratic coefficient moves with nu*t). Mean gradient and rotation add linear terms at t = 0, and at first order in t also constant and quadratic terms. As worded, "cubic and linear" at first order plus "viscosity adds linear" would fail the exact push. The wording is carried over from the first report; its own finding noted even degrees with viscosity, and the page dropped that.

3. [decides] Row 4, "if averages don't vary along x, what is left is the imposed drive, the same at all y". The row speaks of "the fluctuating part" of the whole pressure push. What is left is minus grad P, whose y component is d<vv>/dy in a plane channel: not a drive, not the same at all y. The statement holds for the x (and z) component only. "Pressure makes no xy stress" is worse. A team can read it as "pressure may not act on <uv>", while pressure-strain is a main term in <uv>'s own balance (the page's D line has d<uv>/dt = -(4/15) k S, part of it pressure). Under that reading every sound form fails.

4. [decides] Row 5, "nothing changes". Allowed by the row (no condition excludes it): rotating frame. u(x - Ct) + C solves the equations only if the mean pressure push gains +2 Omega x C. So the exact push changes. The first report said the drive must change with it; the rewrite lost this. Also unsaid: compare at places that ride along, or an uneven flow "changes".

5. [decides] The split. Row 8 excludes mean gradient, rotation, stratification and stirring. The energy budget then only loses energy (walls at rest), so the sole settled state is rest. Row 10 (homogeneous, no walls, inputs velocity chances and viscosity) is the same. A form for settled flow offers none of these states, so "A form for settled flow isn't put out by these [C]", which leaves it bound by B, contradicts "Fails: ... on states it itself offers". Is a settled form bound by all of A: yes (rows 1, 2, 4 to 7 hold at every instant, row 3 in steady flow). Free of C: yes. It must also be free of 8 and 10. A third kind has no slot: a form for flows grown from a stated start (not "every start", not settled); row 12 should bind it if Gaussian starts are among them. "Settled" is not defined. Note too that a settled-only form, whatever the desk says, does not meet the project goal of one rule with no validity window (AGENTS.md).

6. [limits] Row 3 lacks "statistically steady". With time dependence the identity gains d(<v^2>/2)/dt, integrated, so a sound form fails on a transient or pulsating channel that is "fully developed". The row's v is the wall-normal component and y the wall-normal coordinate, while the header has v = u'(x) and y a second place; an outside team can misread it. A form with no viscous loss can be tried only for the sign.

7. [limits] Row 8 lacks: no other imposed force or field (a magnetic field makes a pressure linear in u), rigid walls at rest, no free surface; and "push" must mean the fluctuating part, since weight or an imposed drive sits in the whole push and does not fade.

8. [limits] Row 9 is not an identity without two more conditions: the flow unbounded along the separation, and a finite time from the start. Whether order can arise by itself in a settled state (roll or band patterns with a random phase) is an assumption, not a consequence of "start and drive share nothing random".

9. [limits] Row 1, "zero in total between ... walls" needs averages the same along the walls, or a closed domain. In a developing boundary layer or duct, <p'u'> can flow through the upstream and downstream faces.

10. [limits] Row 10 has no identity and no fail criterion ("Name where it comes from"), though "Fails" is defined as breaking an identity. Two readers can give opposite results: a form with zero push in round flow needs no length; one naming viscosity over speed has named one.

11. [limits] Desk rules (question 3). Not usable as they stand.
 - Rule 6 disagrees with brief.md rule 5, which allows the repair only "if the equations force it" and logs every attempt. Rule 7 says "same rules" and rule 6 states a looser one.
 - Rule 7: brief.md's rules 2 to 4 and its checks are about programs and nets. The page does not say which bind the desk. brief.md also requires that the exact answer pass through the same door and pass; the desk has no such control, and rows 4, 5 and 12 show what that costs.
 - Rule 5 lets one person's hand lines stop an equation; rule 8 says the desk replaces no judge; project rule 4 says nobody marks their own work. No second reader, no dispute step.
 - Rule 2: nobody is named to decide whether a claimed exemption stands. The claim (every state / settled) is not fixed against change on repair.
 - Rule 3 allows a rival form's grower to do the lines.
 - Nothing says the form and the tests edition are fixed by commit before the lines are done, or where results are kept.
 - "How a result reads" has fail / can't be tried / pass; rule 4 has pass / fail / doesn't apply / can't tell. The last two are undefined.

12. [minor] Row 12 "two places ... with a v-times-w part" should say "in general" (it dies as the places part). The header does not say whether A includes the mean pressure push; rows 4, 5 and 8 depend on it. Row 12 does not exclude stirring or stratification. In D, S means the strain tensor in "(3/5) S v" and the shear rate dU/dy in "-(4/15) k S", and W is not defined. Both formulas check out with S, W the symmetric and antisymmetric parts of dU_i/dx_j (own.py: 0.6 and 1.0).

CHANGES THAT LET THE DESK OPEN
C1 Header, add: "A is the whole pressure push; its fluctuating part is A less its average over what is followed."
C2 Row 1: "... zero in total between impermeable or uniformly blown walls, averages the same along them (or a closed box)."
C3 Row 3: "Statistically steady, fully developed channel, ... integrated across, -<u_n d_n p'> = nu <|grad u_n|^2> (u_n wall-normal velocity, n wall-normal direction), positive if there is wall-normal motion. A rule whose average d_n p' given u_n doesn't depend on u_n gives 0."
C4 Row 4: "Averaged over v at a place, the fluctuating part gives zero always. If averages don't vary along x (or z), what is left of that component is the imposed drive, the same at all y; across the flow it is what the mean normal momentum balance needs. So the mean pressure force adds no shear stress to the mean momentum balance. This says nothing about pressure's action on <uv> itself."
C5 Row 5: "... walls and stirring riding too, compared at places that ride along: the fluctuating part is unchanged. The whole push is unchanged without rotation; in a rotating frame its mean part gains +2 Omega x C."
C6 Row 8: "... push over speed, fluctuating part, ... | no mean gradient, rotation, stratification, stirring or other imposed force or field; walls rigid and at rest, no free surface; wall pressure made by viscosity left out."
   Row 9: add "flow unbounded along the separation; finite time from the start. For a settled state whose form claims order that the flow sets up itself: can't tell."
   Row 10: move to D.
C7 Row 12: "... At t = 0: one place, 0 for every v if the chances of the whole field are round, or unchanged under inversion through a point (one mirror, or round one-place chances, is not enough); two places, a quadratic in (v,w) less its mean, in general with a v-times-w part. At first order in t: cubic and linear parts. Mean gradient or rotation add linear terms at t = 0, and constant and quadratic ones at first order. Viscosity adds nothing at t = 0, and even-degree terms at first order." Conditions add: "no stirring, no stratification, no walls".
C8 Split: "Settled = statistically steady. A form for settled flow only isn't put out by rows 8, 10, 11 or 12. A form for flows grown from stated starts is bound by 8 and 12 if such starts are among them, not by 11."
C9 Desk rules.
   2: "... before we run any. The one doing the lines accepts or refuses each exemption in writing. The claim (every state, stated starts, settled) is fixed now and stays for the repair. Form and tests edition are committed before the lines."
   3: "Somebody who has made or grown neither your form nor a rival to it does the lines."
   5: "A fail stops the equation as written, never the idea, once a second reader who grew neither has checked the algebra."
   6: "One try, and one repair only if the equations force it; every attempt is logged and reported."
   7: "Rules 1, 5 and 6 of the test kit apply here; it stays the place for nets."
   Add: "Can't tell: the lines could not be finished. Doesn't apply: the row's conditions exclude every state the form offers."
These nine change conditions and statements only; none adds a demand on a form. I did not judge the text as it would read after them.

WHAT THE PAGE MAY CLAIM: rows 2, 6, 7 are exact quick checks as worded; rows 1, 3 with the missing condition; row 11 for rules claiming every state.
WHAT IT MAY NOT CLAIM: that rows 4, 5, 12 can fail a form as worded; that a settled-flow form is out by 8 or 10; that 10 is a test; that the list is complete (the page does not claim it); that a pass is support.

OWN CHECKS, and how they differ from the first report's
 Rows 1 and 2: the actual pressure of random solenoidal fields in a periodic 32^3 box with uniform mean shear AND rotation, averaged over all translations, every separation: row 1 sum 9e-18, row 2 trace 9e-17 (relative); a control with a non-pressure push gives 0.35.
 Rows 6, 7: by hand (incompressibility at the other place; tower property). Row 3: by hand from the wall-normal energy balance. Rows 4, 5: by hand from the mean and moving-frame equations. Row 12: exact Wick sums over 342 wave vectors. D: angle averages of one wave.
 Row 11: by hand from the pressure equation (quadratic, U.u and Omega.u terms even under the joint turn; viscous wall part odd).

NOT CHECKED: rows 9 and 12's first-order nonlinear degrees by number; walls numerically; D's warnings and its pointer to the step1b report; round_2/s1_t2.py.txt run (read only its head); whether the other nine teams' forms give the needed objects. verify_logs.py not run: the item has no script. Prior literature not searched. No scores, sealed, final-check or closed file opened. Nothing in the worktree changed.
