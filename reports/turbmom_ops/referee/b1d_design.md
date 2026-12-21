# Referee: B1D 1-D benchmark design freeze

REFEREE REPORT  item=B1D design (reports/turbmom_ops/benchmark_1d_design.md)  commit=87db9a9 (judged text c47d98e)  judge_report=reports/turbmom_ops/judge/b1d_design_gate_rev5.md
VERDICT: CONCUR WITH ADDITIONS
Reason: the row rules can be computed and give the lists the judge derived, but the design does not fix which SU2 number is scored. It also has one floor that is inconsistent with its own argument, and its title says more than its headline covers.

OWN READING (written before I read the judge's report; checked against the copy and `git show 87db9a9`, which are byte-identical; c47d98e→87db9a9 changes only the status line, "step 6"→"step 1" and §16)
 1. **The scored number is undefined (design:269-306).** §7 lists in-house 1-D runs and SU2 2-D and 3-D runs. Its tolerances are 0.5% between an in-house run and its SU2 twin, and 2% between two grids. It never says which run (2-D or 3-D, and which grid) gives the scored value, or what happens to a row when a tolerance fails. The U_b⁺ floor is 0.5% and the C_f floor is 1% (design:152-153). So the grid tolerance the design allows is up to four times the band, and two implementers could score a row differently. This is a GATE item 2 fork ("the grids").
 2. **The Re_τ and u_τ floor contradicts the design's own rule (design:153, 162).** The design sets the U_b⁺ floor at half the C_f floor because C_f = 2/U_b⁺². By the same algebra, Re_τ ∝ u_τ ∝ C_f^½, so a 1% floor on Re_τ equals a 2% floor on C_f. The rotating-channel and Couette-Poiseuille rows therefore get a drag band twice as loose as the channel's. This floor was written knowing the v7 outcomes (design:169).
 3. **"Complete" and "world-class" overclaim the headline (title, design:190-195, 173, 125).** The headline leaves out F7 (all free shear), F5, F9 and the phase-2 flows, and T2 profiles never enter it. So the headline is integrals-only, on wall-bounded flows. Families are weighted equally, so F4 (one case, two rows) and F8 (one flow) each make up 1/6 of it. These limits are declared in §4.3 and §10, but not in the title.
 4. Recomputed independently, all matching the judge: Superpipe log thinning gives surveys 4, 8, 11, 14, 18, 21. Rotating-channel greedy targets give Ro 0.45, 0.9, 1.2, 1.5, 2.1, 2.7. Annulus α thinning gives r_i 0.025, 0.05, 0.125, 0.25, 1, 95.5. The curved-channel C_f at R3 is 2.4633e-3 and 5.3248e-3. The F8 sink-flow K values (1.5-2.75e-6) do not overlap the vault's sink-flow K (5.39e-7, 2.70e-7; heldout1.commit.json:49,55), so there is no leak.
 5. goal.md requires that every new flow is scored blind first, before anyone fits on it. §9.8 defers our rules but does not repeat that bar. This is not a conflict, because the design authorises no fitting.

JUDGE FINDINGS CHECKED
 1. P1-P5 resolved: CONFIRMED (design:67-92, 81-82, 325-326, 383, 400/412).
 2. Rotating-channel, curved-channel, rotating-pipe, Superpipe and Cheng row lists: CONFIRMED for the first four by my own computation. Rotating pipe: every Re_τ0 group holds N = 0.25-4, the tie goes to 3020, and cases 20-23 are duplicates of case 19. Cheng: UNCHECKED.
 3. N1 annulus fork: CONFIRMED. The file has an α column (orlandi2025_axial.dat:4), and reading A gives the judge's set.
 4. N2-N4: CONFIRMED as having no effect on any row.
 5. "MAY CLAIM frozen ... solver plan": NOT SUPPORTED as written, because of point 1.

MISSED BY THE JUDGE
- Point 1. It changes what may be claimed but not the freeze: no model runs before the row-list GATE (design:19). Added limit: no B1D score may be recorded until the scored run (dimension, grid, and the rule when a tolerance fails) is fixed in a committed file and gated.
- Point 2. Added limit: the Re_τ and u_τ floors are inconsistent with the U_b⁺/C_f argument. Report this beside every F2 and F3 score.
- Point 3. Added limit: B1D may not be called complete, and its headline may not stand for 1-D momentum transport as a whole, while F7 and F5 are out. B1D does not replace the v7 bar for our rules until those rules are scored on it, which the AGENTS.md bar rule requires.

STORAGE: ok. The stored report opens with its own header ("# Judge GATE: B1D 1-D benchmark design, rev5"), followed by the JUDGE REPORT line. It names c47d98e, which is the text that was judged. It contains no quoted text from earlier reports. §16 carries the judge's limits, with the annulus limit under N1.

NOT CHECKED: the w_ii matches and independence calls; the calibration lists in the defining papers; the KKH, Corenflos, `_cpqs`, compressible, rough-wall and open-channel files; the SU2 options in source; verify_logs (no B1D scripts are committed).

Files: /home/user/transition-research/reports/turbmom_ops/benchmark_1d_design.md, /home/user/transition-research/reports/turbmom_ops/judge/b1d_design_gate_rev5.md
