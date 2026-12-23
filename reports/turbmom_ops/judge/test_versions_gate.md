JUDGE REPORT  mode=GATE  item=test versions wording  commit=e0f54ac

**VERDICT: NOT READY.** The safeguards are mostly right, but five clauses contradict the rest or can be read two ways. Line numbers are SPEC.md.

**FINDINGS, with replacement wording**

1. **decides. Constants (401)** needs a judged derivation for any new constant, and test versions have none. AGENTS rules 1 and 6 are not waived either. "Exempt only from the DERIVATION verdict, including for new constants, which are counted. A derivation note labels each statement exact, assumed or fitted. If the assumption behind a known failure is unidentified, it says so."

2. **decides. Final check.** "A prediction for each family" (367) includes injection/suction, which 428-430 forbids even on paper. "...each family except the final-check flow, which reads 'not run'. Passing the other 115 does not open it."

3. **decides. Promotion (373-374).** Entry leads to scoring, but Scoring again (412) forbids a second score, and a prediction made after seeing the score is none. "Promoted unchanged, it is not solved again or counted twice; its score stands, marked seen, and it has no prediction. Any change makes a new version. The final check needs its DERIVATION verdict and an upheld audit first."

4. **decides. Fitting.** The misfit is listed among things "committed first", so script and result may arrive together, against rule 3. A stopped form could be refitted with new weights. "Flows, data, errors, objective and script are committed before the fit; the result after. All earlier fits and stops of the form are listed, with what changed and why."

5. **decides. Tuning and rescue.** T1 to T3 could be one form with three constant sets. "Each tests a different named assumption; a change of constants, weights or options alone is not admitted. The next is frozen only after the last is audited. No size, sign or pattern of row errors sets a constant or form. Scoring lifts no stop or judge's rejection."

6. **limits. Cap.** It could restart after the review. "Three in total for B1D; a slot is spent once any row is solved."

7. **limits. Freeze list** omits boundary and edge conditions and inputs (355-356). "Everything in 'A version', plus the form used on each flow, or 'cannot run'."

8. **limits. GATE** names no accepted verdict. "FROZEN or FROZEN WITH LIMITS."

9. **limits. Predictions** can be too vague to fail. "Per family: signed error range, rows passed, and the outcome that counts against the assumption. The judge audits hits and misses."

10. **limits. Stop and comparisons (414-418).** A test version could reset the stop or become "best". "It counts as a version without gain, and is never the best or the comparison version."

11. **limits. Use.** "Every quoted score says 'test version, no judged derivation' and names its known failures. It is no Result for a law and cannot check off section 10."

12. **limits. Disclosure.** "Every later version lists what it took from each test version, in its SEEN list."

13. **minor.** Section 12 has no entry. Add one, saying the decision followed the T-ID misfit.

14. **minor.** The register's Final check says "other 117 rows"; SPEC says 115.

**AFTERWARDS, later versions may not claim** that their predictions on these rows were made without seeing a test score, or that they are independent of the test versions. N and M must include them. A pass shows consistency only. The final check stays held back, not blind; the sealed set is unaffected.

**NOT CHECKED:** the owner's decision beyond committed text; scores files, run pages, diagnosis, injection/suction data and sealed files (unopened); any candidate or solver; the full register line by line. The register shows pass counts for versions 1 and 1r, which I saw. No scripts run, nothing edited.

Edith

---

## Second reading, after the wording was replaced

JUDGE REPORT  mode=GATE  item=test versions wording, second reading  commit=6c589d9

**VERDICT: FROZEN WITH LIMITS.** Findings 1-12 and 14 are met. 13 is met in part. Nothing that decides is open.

**STILL OPEN OR NEW**

1. **minor (old 13).** The new entry is at the end of section 13, "Limits of the freeze", not in section 12. It also says "refit ... stopped" without naming the misfit. Move it to section 12: "...after T-ID had ended in MISFIT and the plan built on it was stopped."

2. **limits, new.** The sentence admitting a stopped form is gone; only the duty to list stops implies it. Reading A admits such a form, reading B bars it. "A form stopped by its own plan may enter if the stop is declared; the stop stays in force for everything else."

3. **limits, new.** The sentence on what may be learned is gone. With "no pattern sets a form" (my wording), a strict reader could bar all learning. "Row errors may decide which assumption or family is worked on next, nothing more."

4. **minor, new.** A promoted test version could still be "never the best". "From promotion on it counts as an ordinary version in Stop and comparisons."

**LIMITS ON CLAIMS:** as in my first report.

**NOT CHECKED:** RESTART.md, roster.md and the stored copy of my report, which changed in the same commit; all closed files (unopened). No scripts run, nothing edited.

Edith
