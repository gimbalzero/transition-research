JUDGE REPORT  mode=GATE (again)  item=`push/test-kit/`  commit=7a4ef453  (Eadburga, 29 December 2026)

# VERDICT: CLEARED WITH CONDITIONS
The helper can still give a false fail, and a run-off at one step alone now stops a form. No line's number moved.
[K] own runs, [C] code, [L] their logs.

## (1) Conditions
1. Helper: **in part**, see (2).
2. Energy line: met, -.001 beside the table [C].
3. Warn only: met for 3a, 4b, 6, the table, "no answer" [C].
4. No pass with unanswered nets: met [C, L].
5. Rerun by another: met as a rule in `howto.md`.

## (2) Helper
- The second fault was real, the mend is sound: rival 10 at 1a, wave net, 7e-6 and 8e-5 off on two sets [K].
- **[decides] Only if the plug hands over the whole array of trio averages.** A dictionary over `net.trios` is still accepted and still drops averages silently: rival 10 is then **8.5** and **24.5%** off, a "fail" at 1a [K]. `howto.md` doesn't say so.

## (3) Form Q
- The change follows from my rule, and the page says it plainly.
- **[limits] Left out:** an earlier judge's own program found that fault on own nets (34 of 40 at loss 125). **Form Q stays out by the judged record.**
- Rival 7's plug now reports a run-off, not "no answer", so it still stops. Accepted: its energy reaches -.51 of the largest.

## (4) Check 6: MAY BE USED, AS A WARNING
- "Six pieces" stands in the code at 80149261, when the store held one a set, and never changed. It was fixed *after* the one-piece "can't tell", and reuses those pieces; the first is disclosed.
- The stored pieces give me the same figures: the ride moves the stress by at most .35%, line 1%.
- **[limits]** The pass is earned for the ride only. Without ride, S and U unstirred are compared with themselves; U .00005's miss is still taken from the borrowed value.

## (5) New faults
- **[decides] A run-off at the coarse step alone is a "fail" at 1b, 3b, 3c** [K, mock form]; the design asks for both steps.
- **[limits]** "Warn" hides "can't tell" in the same check (form Q, check 2).

Form C fails at 1z, the hand form at 3c, on two sets [K].

## Conditions
1. No fail through the helper counts unless the plug hands over the whole array.
2. A run-off counts only at both steps.
3. Every "can't tell" is listed, also beside a warning, and whether 6 was run.

**May be said:** "Failed the kit: this equation, as programmed, breaks [demand] on small made-up nets." "Passed: no stopping line was crossed", with warnings and "can't tell" listed.
**May not:** the idea is dead; right, close or better than another; form Q is back; check 6 shows a form wrong.

## Not checked
Checks 2, 4, 5 and form Q rerun; new flow draws. `verify_logs.py` can't take .txt.
