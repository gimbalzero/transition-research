# Derivation entry template (paper first)

Copy into `reports/turbmom_derivations.md` as `## DNN (date). <question>. Status: <OPEN | READY TO FREEZE | FROZEN as RNN | BROKEN: assumption Ak | SURVIVED RNN>`.
Every proposed law starts here. No solver is run on a law until its entry passes the judge in DERIVATION mode.

1. **Question and literature.** What is asked, and what the literature already says (search first; cite).
2. **Governing equations.** The exact equations used (mean momentum, the k or Reynolds-stress budget, continuity),
   the flow's geometry and the symmetries invoked.
3. **Exact consequences.** Everything that follows with no closure: integral identities, similarity forms,
   asymptotic limits (y → 0, centreline, edge, high Re), realizability, invariance. Each one is checked by the
   check script.
4. **Closure assumptions.** A table: `A1 … An`. For each, give the statement, the physics that justifies it, and
   where it should fail. Link each to `reports/turbmom_ops/discriminator/assumptions.md` (new ones are added there).
5. **Derived results.** Scaling, coefficients and limiting behaviour that follow from items 2–4. For each
   coefficient, say whether it is fixed by the equations, fixed by an exact limit (e.g. the log law), or calibrated
   (the data, the commit and the flow it was calibrated on). The count of calibrated constants is stated.
6. **Prediction.** One quantitative prediction for a case that could prove the law wrong, chosen where an assumption
   is most strained. Preferably a case that a standard model (k-ω 2006, SA) fails. The number comes from the
   derivation alone. State three uncertainties **separately**; never merge them into one band:
   - **prediction uncertainty**: carried through from the stated ranges of the assumptions and constants (what the
     theory does not pin down);
   - **measurement spread**: of the target, from committed data (disagreement between experiments or DNS, definition
     conventions);
   - **numerical error**: of the eventual computation (two-grid change, solver or treatment difference).
   The falsifying outcome is stated against all three: the law fails if the measured value lies outside the
   prediction interval by more than the measurement spread plus the numerical error. A wide prediction interval is
   itself a finding: it says where the theory is too loose to be tested.
7. **SEEN.** Every data set, log or result on the prediction case that the author looked at before writing items
   4–6.
8. **Unresolved.** What the equations do not settle, and what would settle it.
9. **Check script.** `validation/turbmom_dNN_<topic>.py` with a committed `.log`. It checks the algebra (sympy where
   possible), each exact consequence and each limit numerically, and evaluates the prediction. It does not run a
   solver on the prediction case.
10. **After the test (feedback).** If the prediction failed, name the assumption that broke and the evidence, then
    update the assumption ledger. A failed law returns to item 4; it is not patched with a new constant.

## Claims file (required from 2026-12-12)

Each derivation sent to the judge has a claims file, `reports/turbmom_ops/claims/<id>.json`
([format](claims/README.md)). It lists every exact consequence, closure assumption, data observation and frozen
prediction of the entry, each with its kind and its evidence. `python tools/check_claims.py` must pass before the
judge is called, and the judge checks that the kinds match the entry's own ledger.
