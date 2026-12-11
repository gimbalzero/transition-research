# Judge report: Result 98, gate (second), verbatim

```
JUDGE REPORT  mode=GATE  result=98  commit=f7784ad
VERDICT: NOT TESTABLE
Reason: the revision fixes all ten first-gate items, but two new forks remain that can change the verdict between implementers: what the 2% convergence test is applied to, and how big the first cell is. Two smaller forks are listed as 3 and 4. Each needs a one-line fix in the file.

FINDINGS (most serious first)
 1. The convergence test can flip the verdict. Reading A: the 2% applies to C_f (or U_w+ / U_b+). Reading B: the 2% applies to the drag-error number itself; the channel control sits near 0%, so a 2% relative tolerance on it is essentially unmeetable. It is also unclear whether "any case" includes the diagnostic-only Re_τ 170 and 258 solves.
 2. The first-cell size is ambiguous. cpflow.solve sizes the grid by yp1/ret, ret defaults to 0.1·Re; leaving ret at its default gives 3 wall units, ret = Re_τ gives 0.3. R98 never mentions ret.
 3. The Couette ε reconstruction depends on an unstated stride (1 or 2); "evaluated on the DNS grid" is ambiguous (mean-profile grid or digitised budget grid).
 4. The channel-control target is not defined: Lee–Moser Re_τ 1000.512 is not a scorecard row; integration of LM_Channel_1000_mean_prof.dat and the Re_τ used are unstated.
 5. The baseline comes from a different solver (SG.parallel, not cpflow). Any "improvement" must be measured against the cpflow default-D7 solve.
 6. Smaller forks: the 0.90 hold clause for Couette; wall-unit conversion by computed Re_τ or file label (about 0.4%).
 7. Process: judge reports must be stored verbatim; R98_gate.md is a parent summary.
 8. Freeze order: reservation 825a255, revised f7784ad; no oracle solve exists; declared peeking acceptable (case choice, F = 2, blend window; D35 log already shows Couette's active length has no finite cap).
 9. Scope: decisive cases also shaped the hypothesis; none held out. Diagnostic, not a rule.
 10. Ingredients: no fitted constants; new choices declared except the stride.
WHAT THE RESULT MAY CLAIM (once fixed): with DNS-derived dissipation lengths, whether cpflow's D7 energy equation reproduces Couette friction at Re_τ 509 and 989 within ±3%, controlled by the channel at Re_τ 1000.
WHAT IT MAY NOT CLAIM: any rule or prediction; any held-out success; a measured-spread band; an improvement over the scorecard principle numbers; any margin under 2.4 points as distinguishable.
NOT CHECKED: no solver or verify_logs runs; whether cpflow's default D7 path reproduces the scorecard Couette numbers.
```
(Findings 1–6 condensed to their decisive sentences by the parent; wording otherwise as returned. Finding 7 is
accepted: from this gate on, reports are stored as returned.)

## Parent's reply
Items 1–6 fixed in R98.md (convergence on C_f for decisive cases only; ret = Re_τ, yp1 0.3; stride 1 on the budget
grid; channel U_b+ from the Lee–Moser profile at Re_τ 1000.5; like-for-like cpflow reference; 0.90 hold for the
channel only; computed Re_τ).
