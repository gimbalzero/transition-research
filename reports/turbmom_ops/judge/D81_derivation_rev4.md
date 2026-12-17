JUDGE REPORT  mode=DERIVATION  item=D81 §7 (revision of the §6 K2a freeze)  commit=a676849
VERDICT: SOUND WITH LIMITS. K2a may run only after required fixes 1 and 2 below are committed as a dated amendment, before any turbulent eigenvalue is computed.
Reason: all five rev3 fixes are closed and the manufactured check is a real test of the discretised physics rows, but one class definition still has a fork that can turn a KILL into no verdict, and one function argument is unstated.

WHAT I RAN AND READ
- `python3 tools/verify_logs.py --jobs 2` on the manufactured, base and operator checks: all three OK at a676849 (31 s).
- I read rolls.py in full, the §6 and §7 text, the rolls.py diff since baae3ef, both new scripts and the draft registry.
- Hand checks:
  - the Ω equation from the curl of the v and w equations;
  - the cancellation of vortex stretching in 2D-3C;
  - A21 = Om + ψzz = −ψyy;
  - the QCR commutator form;
  - (O·b − b·O):A = 0 when b ∝ S;
  - the exactness of the k step (every row is at most quadratic in k);
  - the Schur back-substitution in `full_vector`;
  - the units of g and β⁺.

(1) THE FIVE FIXES
1. Closed.
   - (a) Second order on every row, for all three models (log ratios 3.76 to 4.03).
   - (b) The lift-up block matches to 6.1e-11. It uses a general U(y), not just Couette, which is a stronger test.
   - The substitution for the promised analytic Jacobian is disclosed.
   - `colour=False` now fills whole columns, so check 3 (difference 0) does verify RADIUS. The stencil is common to all b_models, because b is pointwise in A and ω.
2. Closed except for finding 1.
3. Closed. τ_w can now fail: it reads 1.0003 on G1 and 1.0001 on G2.
4. Closed.
5. Closed. A8 now has a justification and an expected failure, the numerical parameters are registered and the base-probe numbers are committed.

(2) THE MANUFACTURED CHECK
- It is independent of the discretisation and assembly. It imports only the grid and QCR_FLOOR, and it builds A from ψ symbolically rather than through Om.
- It is not independent of the continuous equations or the b formulas, which are transcribed identically. Those were hand-verified in rev3 and again above, so this is acceptable.
- It covers all the terms you asked about. The fields vary in z on top of a sheared base, so all of these appear in the tested rows:
  - lift-up, through the convection terms;
  - the R23 and R33 − R22 forcing of Ω, including the base normal-stress-difference × δk coupling;
  - the face R12 divergence;
  - P, the ω source and both diffusions.
- The rdt2-specific part is about 100× the n 80 error in the Ω row and about 1700× in the u row. The QCR-specific part is about 50× in both.
- The changed test field is legitimate, not a weakening:
  - k = 0 at the walls holds in every real case, for the base (rk[0] = k[0]) and for the perturbation (an algebraic row). The wall-node stress and its perturbation are therefore identically zero.
  - nz 128 only resolves the nonlinear harmonics of the test fields. The operator uses only the first harmonic at nz 8, and aliasing onto it starts at the ninth harmonic, at O(ε⁸).
- Not validated by any committed run, none of it decisive:
  - per-term sensitivity (only per-model aggregates are shown);
  - rows where ω is very large near the wall (ω about 1480 in wall units);
  - the turbulent eigen-solve, which has no known answer;
  - the (a′) thresholds, which are hard-coded after the first run.

FINDINGS
1. Verdict-changing fork. GROWS-NO-ROLL requires that "the peak is interior". The scan runs over [0.3, 30], but the GROWS window is [0.4, 25], and a refined peak can fall in (25, 30) or (0.3, 0.4) without being a scan end.
   - Reading A ("not a scan end"): D81 is GROWS-NO-ROLL, so KILL.
   - Reading B ("inside [0.4, 25]"): D81 is UNRESOLVED, so no verdict.
   - "On both grids" is also unstated for the window, in both GROWS and GROWS-NO-ROLL.
2. Fork in the roll share. §6 does not say which β is passed to `roll_share(qhat, beta)`.
   - β⁺ is consistent with the wall units of the code.
   - βh scales v by Re_τ = 500, which can flip GROWS-NO-ROLL to GROWS.
3. Minor, immaterial at the logged numbers. §7 says the Couette bulk check "is not counted", but base_check.py:61,66 counts the Couette bulk check against komega and the G1-vs-G2 bulk check (0.31%).
4. Minor. §7 calls A7 "an exact consequence, given the stress model", while the registry labels it "chosen".

(3) The classes and the decision rule are complete over {GROWS, GROWS-NO-ROLL, DECAYS, UNRESOLVED} × VOID, except for findings 1 and 2.

(4) I found no bug in rolls.py that would change a verdict. `wall_shear` omits (1 + ν_t), which is correct because ν_t = 0 at the wall.

REQUIRED FIXES
1. Define "interior" in GROWS-NO-ROLL, and the grids to which the [0.4, 25] window applies.
2. State the β argument of `roll_share`.

WHAT IT MAY CLAIM:
- The discretised u, Ω, k and ω rows match the stated equations at second order for boussinesq, qcr and rdt2.
- The lift-up block is exact.
- The bases are converged, with τ_w within 0.03%.

WHAT IT MAY NOT CLAIM:
- Any validation of the b formulas beyond the hand check.
- That the turbulent spectrum is checked against a known answer.
- That C1's behaviour is a known answer.
- That any outcome is more than screen-grade.

NOT CHECKED:
- Per-term sensitivity: I am limited to re-running committed scripts.
- Newton convergence on G3.
- Near-degenerate leading modes in Couette.
- Baumert's premises.
