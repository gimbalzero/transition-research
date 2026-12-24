JUDGE REPORT  mode=GATE  item=B1D ASBM page  commit=fe19988e
VERDICT: NOT TESTABLE as written.
Reading R4 disagrees with the report's own computed figure, and one formula diverges where rotating rows can go.

Per item
1. Equations, constants: match the report on every page I compared. R1, R2, R3, R5, R6 accepted; R4 not settled.
2. Name: conditional. 3. Disclosure: not enough. 4. Extensions and "cannot run": accepted with limits. 5. Checks: incomplete.

FINDINGS
1. [decides] R4. The 1/6 is printed on pp. 59, 60, 65 and 72; exponent 1 on pp. 72, 77 and 79. Figure 5.1 (p. 87, homogeneous rotating shear, not a row) tests it, and the page does not use it. My own solve of eqs. 5.1-5.5, P/eps:

| eta_f | Fig. 5.1 (read by eye) | F/Ce = 1 | power 1/6 |
|---|---|---|---|
| 0.02 | 3.3 | 3.30 | 3.51 |
| 0.3 | 3.1 | 3.11 | 3.40 |
| 1.0 | 4.15 | 4.16 | 5.81 |
| upper P/eps = 1 | about 1.8 (text: 1.96) | 1.82 | 2.20 |

 - Exponent 1 is far off: 6.3 at eta_f = 0.3.
 - Eq. 4.74 with alpha 0.5 gives sigma_w 1.447 without the power and 1.397 with it (report: 1.45). So "sigma_w computed for that" is not shown.
 - Two forms fit equally here: F = Ce, or C_T and C_P proportional to F. They differ in a channel. The printed text still says 1/6, so this is an open conflict, not a proven misprint.
2. [decides] For eta_m < 1 and eta_f below about -sqrt(3)/4, phi0 and chi0 (3.50, 3.52) diverge. The fit is stated only for (2 eta_f)^2 <= 3/4 (p. 24).
 - eta_m = 0.95, eta_f = -0.5 gives phi* = -2500.
 - Round-off is enough: eta_m = 1 - 1e-12, eta_f = -3 gives -470. Spanwise-rotating channels reach large |eta_f| where dU/dy goes to 0.
 - The page gives no rule for either case.
3. Readings:
 - R1 forced: p. 18 calls the unsuperscripted a the final tensor. With 5 and 6 it also reproduces Fig. 5.1 once the power is dropped.
 - R2 forced: p. 28 defines the subscripts as values along the lines; p. 81 says beta is unity.
 - R3 strongly supported (eq. 4.47, "2 x 0.25", 4.74), but 4.76, 4.78, 5.9 and 5.10 all print it without the 2.
 - R5 forced (pp. 65, 73, 77). R6 forced (p. 76: eta_f = -2 Omega/S).
4. [limits] Disclosure omits:
 - the form of beta1 was also chosen on rotating channels (p. 29);
 - Ce, Cl2 and L were optimised on channel DNS at Re_tau 395 and 590 (p. 80), and Ctau on channel wall values (p. 56). The fixed channel is therefore a calibration flow too.
5. [limits] One u_tau for unequal walls is an inference: p. 78 also says u_tau "may be different on different walls". This touches the rotating channel, listed "as published".
6. [limits] F5 and F6 "cannot run": right. F7 and F8: allowed by SPEC, because no edge form is stated. Page 70 alone does not show it; it reports a violated constraint and cites free-shear results by Haire. The 86/31 count is right.
7. [minor] The readings script reproduces (verify_logs OK).

BEFORE ROWS RUN
- Findings 1 and 2 resolved in the page and judged again.
- Fig. 5.1 reproduced, then Figs. 5.2-5.4, and rotating Figs. 5.5-5.12 at non-row conditions.
- Tests on both sides of eta_m = 1, at large |eta_f|, and for the root of r.
- SPEC section 8 checks. Second code on channel, pipe and Couette, within 0.1%; other flows without one are marked "single-code".

WHAT IT MAY CLAIM: once 1 and 2 are settled, "ASBM, Langer & Reynolds 2003, as reconstructed here (readings R1-R6)", with extensions marked by row.
WHAT IT MAY NOT CLAIM: "the published model" without that qualifier; blindness on fixed or rotating channels; a family total comparable with columns that run every row.

NOT CHECKED: RLK02, Haire 2003, Pecnik 2012; any channel solve; the size of finding 1 on a row; how often rotating-pipe or curved-channel solutions enter finding 2's region.
Worktree removed; repository unchanged.
