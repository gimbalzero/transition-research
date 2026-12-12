# Discriminator report: R105 (DESIGN mode)

Note: the design was requested under the label "R104"; that number already belongs to the backward-step design (D39), so this result is R105. The text below is verbatim and says R104 where R105 is meant.

Stored verbatim (2026-12-12, main at 0c005fb).

```
DISCRIMINATOR REPORT  mode=DESIGN  commit=0c005fb

CLAIM: At the default cap of 40, the scored wall-jet values (r61 via walljet.march; Principle via sigma.march) are not converged. When every marching step is converged and y_m is interpolated, the model gives a different, reproducible state (r61: S≈0.076, y_m/y½≈0.122), and that state is the solution of the model equations.

RIVALS (each one fits what has been seen)
R1 Claim. S settles at caps of 100 and above (0.0759/0.0761/0.0761), and three repeats agree.
R2 Spurious branch. The Picard map does not contract, so a long iteration can walk into the soft-tail fixed point while the sharp state is also a valid fixed point. The jump between cap 60 and cap 100 is a switch from one branch to the other, not a convergence.
R3 No fixed point. About 9% of steps still cycle at cap 400 (the τ_o argmax, walljet.py:55). The result then depends on the scheme: relaxation, Newton, or a frozen site.
R4 Resolution. With 226 outer points, S at cap 40 is 15% above the outer-refined value (r61_gridcheck: 0.0586 at 7201 points), so the step-to-step error is O(cell). The cap gap may disappear on a refined outer grid or at smaller dx.
R5 Bistability through history. λ_E is fed back outside the Picard loop (vE_s smoothing, 1% edge, ufloor 1e-2), and it already gave a metastable soft tail at dx 0.01. The cap only triggers the switch. Both states persist, and local S has not reached similarity.
R6 Diagnostics. y_m is read at a grid node. 0.1317/0.1220 is 1.080, about 2.2 cells of ratio 1.0344. For S this rival is mostly excluded, because de/y½ (1.85 against 2.27) shows that the field itself differs.

DISCRIMINATING RUNS (one solver, the scorecard r61 walljet job; baseline is cap 40 at 0c005fb on the same machine)
Grid: y = [0] ∪ geomspace(0.2,2000,274) ∪ geomspace(2000,4e6,N_out+1)[1:], as in the gridcheck_common helper. u0, β, ufloor and the fit window x > x_end/2 are as in scorecard.py:431-440.
Log for every run, per step: the iteration count, the final r = max|Δu|/U_m, and any change of site. Per record: λ_E, de/y½, and y_m interpolated by a parabola through argmax±1. Also log local S over the windows [1.5,3], [3,6] and [6,12]×10⁵, and the M-monotone flag (the scorer returns NaN if it fails).

A. Cap and resolution: cap ∈ {40, 1000} × (N_out=226, dx 0.005), (226, 0.0025), (1801, 0.005). Six runs, about 60 min.
B. Restart swap (needs a state-in option): from the cap-40 field at x=3e5, including λ_E, vE_s and Q_old, march to 6e5 at cap 1000. Then the reverse, from the cap-1000 field at cap 40.
C. Scheme. All at cap 1000, N_out 226:
  (a) nut ← 0.75·nut + 0.25·neq;
  (b) frozen site: io* = argmax|S·tb| fixed at the first iterate of each step;
  (c) control only, because it changes the rule: τ_o = Σ|tb|w / Σw with w = (|S·tb|/max)^8 over the outer region.
D. λ_E replay at cap 40, with λ_E(x) prescribed from the cap-1000 run, interpolated in x.

Predictions (S, then y_m interpolated). The uncertainty is ±0.15% in S, from the rounding spread and the cap-200/400/1000 repeats, plus ±1 cell in y_m before interpolation.

| run | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| A at 226/0.0025 | gap ~13% persists | persists | persists | shrinks | persists | S persists |
| A at 1801 | cap 1000 stays soft (de/y½>2.1) | either | either | gap <2% | persists | – |
| B cap 1000 from sharp | → soft, S_loc→0.076 | stays sharp, steps converged | does not converge | – | stays sharp | – |
| B cap 40 from soft | → sharp | stays soft | – | – | stays soft | – |
| C(a,b) with ≥99% of steps at r<1e-8 | 0.076±0.0015 | 0.067 | spread >2% between a and b | – | – | – |
| D | ≈0.076 means the branch is set by λ_E | ≈0.076 | – | – | ≈0.076 | – |
| y_m interpolated, cap 40 vs cap 1000 | differ >3% | – | – | – | – | differ <1% |

What each run separates:
- A separates R4 from all the others by 13% against 0.15%.
- B separates R1 from R2 and R5 (it is the decisive one).
- C separates R3 from R1 and R2.
- D separates "per-step error" from "λ_E branch".
- y_m interpolation tests R6 against a 1-cell quantum of 3.4%.
The total is about 2.5 h on one core: the cap-1000 runs at 226 points take about 4 to 5 min each, and the run at 1801 points about 20 min.

THE SINGLE OUTCOME THAT REFUTES THE CLAIM: in B, a march at cap 1000 started from the cap-40 field at x=3e5 stays sharp (de/y½<2.0, local S within 2% of 0.067), with ≥99% of steps converged to r<1e-8. That would make the sharp state a solution as well, and the claim says it is not. A second refutation is C(a) and C(b) both converging and disagreeing by more than 2%.

CONTROLS AND BASELINE
- Defaults stay bit-identical: the new cap or scheme goes behind an option. The parallel wall flows and every non-wall-jet row must be unchanged.
- k-ω 2006 wall-jet row: bit-stable and unchanged at S 0.0991 and y_m 0.1027 (sigma path, picard 50). Also log its residual and cap hits.
- Principle row (sigma.march): repeat the same cap {50, 1000} sweep and the interpolated y_m. Its convergence has not been checked.
- State every number against cap 40 at 0c005fb on the same machine (0.06708/0.1317), with the k-ω row as the scorecard standard model. Both of the two resolutions must be converged runs.

RESIDUAL AMBIGUITY
- If B shows that both states persist under converged steps (R2 or R5), no feasible run says which state "is the solution": the marched equations are non-unique. Only data on the outer tail (de/y½ or the 1%-edge profile, e.g. Eriksson 1998) could pick one, and that is a physics question, not the claim.
- If C(b) converges but C(a) does not, the claim's state is defined only relative to a site convention, which is a rule question.
- R4 at 7201 outer points has not been tested with converged steps. The 0.076 at 226 points may be irrelevant to the grid-converged value (0.0586 at cap 40).

SEEN: I computed nothing. I read walljet_march_convergence.md (sections B, C and item 4), r61_gridcheck.md sections 1-1d, walljet.py:1-227, sigma.py:655-672 and 860-940, and scorecard.py:429-447.

NOT CHECKED
- Whether sigma.march hits its cap of 50.
- The actual cost of cap 1000 at 1801 outer points.
- Whether the r61 β guard (λ_E ≤ W/2) is active in either state.
- The judge reports for R61 and D44.

Files: /home/user/transition-research/src/turbmom/walljet.py, /home/user/transition-research/src/turbmom/sigma.py, /home/user/transition-research/src/turbmom/scorecard.py, /home/user/transition-research/reports/turbmom_ops/walljet_march_convergence.md, /home/user/transition-research/reports/turbmom_ops/r61_gridcheck.md
```
