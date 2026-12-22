JUDGE REPORT  mode=GATE rev2  item=B1D, versions of our own rule  commit=dd139cb

**VERDICT: FROZEN WITH LIMITS.** Versions of our rule may be scored on the 117 rows under this text. The final check may not be opened until the two B4 sentences below are in.

- **B1 closed.** Version 1 is the six numbers "with no added option", exempt from three conditions only, with a judged statement of the form used on each flow. That statement is still owed.
- **B2 closed.** "A version that keeps a number or choice of an earlier version keeps its calibration rows too, and they are left out of that count."
- **B3 closed.** Candidate, screen (paper included), the count M and the time of logging are all defined. Solving on a row in the 1-D solver before scoring is forbidden.
- **B4 partly open.** The first set of wordings, from my report on cc5fd3e, is in. **The stored rev1 is that report. My later one on c3fc4ac, which replaced it, is not stored**, and its two B4 points are missing:
  - *When the check opens:* "The check is opened only after the judge has upheld the pass on the 117."
  - *Section 8 against the ban on solving that flow:* "The section 8 checks of our rule on this flow are made then, before the two rows are run, away from the rows' parameters, and report agreement between codes only."
  - Neither affects scoring on the 117, so they do not block version 1. They must be in before any version is scored, so that they are not written after a pass is known.
- **Item 8 closed.** The stricter reading holds, and a refit that loses an outside row is not adopted.
- **C1, C2, C3, C4, C6, C7, C8 (numbered as in the stored rev1): taken correctly.** C5 is covered by "M is quoted wherever the version count is".

**Limits to carry with every score:**
1. The final check is held back, not blind: its targets are printed in the repository. It is one simulation at one condition, with a chosen 1% floor.
2. If a version misses the check, any later 119 of 119 has had no final check and must say so. SPEC does not say this yet.
3. Every failed version now counts as a judged negative. By `lines.md`, three in a row on one foundation mean changing it in kind or benching it, **even if each passed more rows than the last**. That is stricter than the stop rule, and it is consistent, but it will bind first.
4. [minor] The SPEC status paragraph and section 13 still do not mention versions or the final check.

**Also checked:** only `AGENTS.md`, SPEC, `versions.md` and the stored report changed since c3fc4ac. No centre, band, input, status or script changed; the script's SHA-256 is still `64b34a73...9f99d`.

**Not checked:** the owner's decisions beyond the committed text, whether any screen has gone unlogged, any solver, `check_repo.py` and the tests.

---

JUDGE REPORT  mode=GATE rev2  item=B1D, versions of our own rule  commit=89920fb (my rev2 on dd139cb is already sent; this confirms what changed since)

- **B1, B2, B3, item 8: closed**, unchanged since dd139cb.
- **B4: closed.** Both sentences are in: the check opens "only after the judge has upheld the pass on the 117", and the section 8 checks on that flow are made then, off the rows' parameters. "Held back, not blind" and the note on a later full pass are in too. Both rev1 reports are now stored.
- **VERDICT: FROZEN WITH LIMITS.** The final-check condition in my dd139cb report is lifted. Version 1 still needs its judged per-flow statement, and the three reference columns in and judged.
- **Limits that remain:** the final check is one simulation at one condition, with a chosen 1% floor. Every failed version is a judged negative, so three in a row on one foundation trigger the `lines.md` turnover even if each passed more rows.
- **[minor]** The SPEC status paragraph and section 13 still do not mention versions or the final check.
- **Changed since dd139cb:** SPEC (section 9 and one section 12 row) and the stored report only. No centre, band, input, status or script changed; the script's SHA-256 is still `64b34a73...9f99d`.
- **Not checked:** the owner's decisions beyond the committed text, unlogged screens, any solver, `check_repo.py` and the tests.
