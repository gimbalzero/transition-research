# Judge report (verbatim): DERIVATION, DERIV_LRA_T 9.12 step 5, commit 6664731 (2026-12-15)

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.12 step 5  commit=6664731
VERDICT: ACCEPT WITH FIXES

The gate can be run, but four things must be fixed in the text before its result can be read. The zero-flux G7 is presented as "not a new closure", but it is a boundary condition at both window ends, and no check shows its discrete form is consistent. The run's role is close to the 9.9 F5 gate but not the same. The evaluability and convergence rules still contain forks.

Note: HEAD moved to 083f3a8 while I was reviewing; that commit adds fp81_a6_gate_resolved.py, "written, not run". I judged the text at 6664731 and read fp81 only for information. No fp81 log exists.

FINDINGS (most serious first; DERIV_LRA_T.md lines at 6664731)
1. **Zero-flux G7 is a boundary assumption (L1292-1295).**
   - The weak form −W⁻¹DᴴWνD − ν imposes the natural condition νf′ = 0. It does so at both ends, not only at the window bottom: _fd_matrix uses one-sided stencils at both ends.
   - So the top treatment at ξ_max changes too, where ν ∝ ξ is 3000 times its value at ξ_min. The text does not mention the top.
   - The committed A7 (markov.subgrid_op docstring) never stated a boundary condition. Stating one now is a closure choice.
   - It can be defended: the window is already closed for S1 (step 4c, Neumann G_N), and ν → 0 at a true wall. But it must enter the ledger under A7 or W, with that justification and its expected failure: nonzero subgrid flux through ξ_min when the window bottom is not the wall.
   - Its negativity is exact by construction (W > 0, ν > 0). fp77 shows only that it removes growth, not that it is a fix.
2. **No check shows the zero-flux operator is consistent.**
   - D is a 6th-order finite-difference operator with one-sided closures, used with trapezoid weights. That pair is not SBP.
   - I summed column 1 of DsᵀT by hand with the standard coefficients and got 1.45, where an SBP pair gives 0. Hence (W⁻¹DᴴW F)₁ has a spurious term of order F/(hξ₁) for a constant flux F. That term grows as 1/h, so refining makes it worse. I did not run this check.
   - fp79 (sketch) shows that the same D* transposition in S1 raises edge eigenvalues 30-60 times.
   - What is owed before the run is a committed check that G7_zf reproduces (νf′)′ − νf on smooth f in the interior rows, and how far from the edge.
3. **The run's role and branches are forked (L1302-1304, 1313-1316).**
   - "This run tells whether it is worth deriving a⁗" maps no outcome to a decision. The open question is whether a FAIL here sends A6 to paper, as F5 says, or leaves it to the a⁗ repeat.
   - fp81 at 083f3a8 still prints "A6 NOT within 10%: not frozen, to paper". That is the line misread in step 3.
   - The state used is neither the F5 "a‴ smoke state" nor an a⁗ state. It is the n=32 R, produced with the defective G7, interpolated, with g re-solved using G7_zf. So the run may not be called "the 9.9 F5 gate". It is a screening measurement of A6 at a non-fixed-point background.
4. **Forks in the rule (L1310-1312).**
   - (a) "max m ≤ 1" has no tolerance. fp72_operator_memory_diag_a3_n4000.log already shows max m 1.002 at φ=1.571. Read strictly, an overshoot of 0.2% makes the run not evaluable; read with rounding, it does not.
   - (b) Does the NSTEP 8000 run also have to be evaluable?
   - (c) Is "agrees within 2%" |r64/r48 − 1| or |r64 − r48|?
   - (d) PASS is decided on n=64, but the step check is only at n=48.
   - (e) No end point is given if n=80 also fails to converge.

5. **The evidence is overstated (L1296).**
   - fp80 checked 2 of the 8 angles, at τ=∞ only, with g solved using the committed G7, not G7_zf. Since S1 depends on g, "no S1 direction grows there" does not carry over to this operator.
   - fp77 tested G7_zf at n=27/32/37 with the a″ production, not at n=48/64.
   - fp80's edge eigenvalues are unconverged (−30→−41, −35→−47) and changed sign. So "resolved edge" in the title is not shown.
6. **The definition of a⁗ drifted.** L1245 defines a⁗ as zero-flux G7 and S1. Step 5 drops zero-flux S1 and adds n≥48, without saying so. The step 4c reasoning may justify the change, but it must be stated.
7. **The interpolated background is acceptable for comparing m and g at one R** (same R, same g, same G7_zf), provided finding 3 is applied. It carries n=32 edge content shaped by the old G7. State this as a limit.

WHAT THE RESULT MAY CLAIM: the ratio ∫m/∫g of the G7_zf operator response to the scalar memory at one interpolated a‴-derived background, at n=48/64, and whether it is bounded there.
WHAT IT MAY NOT CLAIM: that the 9.9 F5 gate is met or failed; that A6 is measured at any fixed point; that the edge is resolved; that G7_zf is "not a new closure".
NOT CHECKED:
- I did not run or execute a consistency check of G7_zf. Running new code is outside my rules; finding 2 is an analytic hand calculation.
- I did not run fp81 or fp72.
- I did not reproduce fp78 or fp79.
- I re-ran fp77 and fp80 with verify_logs; both OK. That run was at 083f3a8, which differs from 6664731 only by the new fp81 file.

Files: /home/user/transition-research/reports/turbmom_ops/first_principles/DERIV_LRA_T.md, /home/user/transition-research/reports/turbmom_ops/first_principles/fp77_edge_flux_check.py, /home/user/transition-research/reports/turbmom_ops/first_principles/fp80_s1_edge_resolution.py, /home/user/transition-research/reports/turbmom_ops/first_principles/lra_t/grid.py, /home/user/transition-research/reports/turbmom_ops/first_principles/fp81_a6_gate_resolved.py (at 083f3a8)
