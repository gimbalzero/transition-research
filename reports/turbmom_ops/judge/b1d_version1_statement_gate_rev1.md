JUDGE REPORT  mode=GATE rev1  item=B1D version 1 statement  commit=0a4de96f (against b427351f)

**VERDICT: FROZEN WITH LIMITS.** All twelve wordings and all nine finding corrections are in. No change of form and no new fork that decides a number.

## DISCLOSURE
While looking up the definition of Re_m, my search of `tools/b1d_rows.py` printed a line holding wall friction-velocity ratios of the injection/suction flow. These are target-related. My ruling on that flow's form was delivered before this and is unchanged. I do not repeat the values. I did not open `data/channel_injection_suction`.

## THE TWELVE WORDINGS

| # | Item | State |
|---|---|---|
| 1 | Couette-Poiseuille walls and inputs | in; additions checked against the CPQS, KKH and Corenflos READMEs, the Cheng table header and the R43 script: correct |
| 2 | Q7, mid-gap and no-solution clause | in |
| 3 | Q3, jets and wake start | in |
| 4 | Q3, mixing-layer start | in; the added note that L is R18's length scale is right |
| 5 | Q6, mixing rows "not run" | in; "candidate cause, not a proof" kept |
| 6 | r_b | in |
| 7 | Q1, momentum-balance stress | in; docstring citation removed |
| 8 | Q2, Q4, Q5 "version 1 uses" | in |
| 9 | Q8, rotation against roughness | in |
| 10 | Section 3, CPQS and mid-gap commits | in |
| 11 | Section 4, 50 and 54 | in; 50 + 54 + 2 + 13 = 119 |
| 12 | Six fitted numbers plus the chosen items | in; see finding 1 |

## THE NINE FINDINGS
Findings 1 to 9 are all corrected, including the small points under 9: the mid-gap commit, the two-minute annulus gap, the q = 0 trap, the τ̂ > 1 condition and R50's false remark.

## WHAT ELSE CHANGED
- **Definitions added in section 2.1 agree with the evidence I checked.** This covers Re_b (pipe, open, rotating and curved channel), R_b, Re_c and Corenflos' Re_τ = u_τ(h/2)/ν. "Or flow rate" was removed from the channel row, which is right: all five channel rows are driven by Re_τ.
- **The merge from main also brings a SPEC section 4 change** on Coriolis production, marked "not yet judged". It applies only to rules that carry the Reynolds stresses. `principle-c1` does not, so version 1 is unaffected. I did not judge that change.

## RULING: Re_m AND V/U_m
**They may stay open on this page until the final check is opened.**
- They define the benchmark row's input, not the rule. The form τ = τ₁ + VU − Gy does not depend on them.
- The definition is already on record outside the closed directory: `tools/b1d_rows.py` reads Re_m = 2δU_m/ν, δ being the half gap, and builds V/U_m on the same U_m. The 1-D solver branch uses the same one (ν = 2/Re_m, half gap and U_m set to 1).
- **Condition:** when the check is opened, version 1 uses exactly the definitions used for the three reference columns on these rows. No other choice is open to it.

## FINDINGS (none decides)
1. **[minor]** "The chosen items" reads as a full list of five. The registry classes 26 entries as "chosen", among them the similarity domain and the 1e-9 frictionless-wall threshold. "Among the chosen items" would be exact.
2. **[minor]** The status line says "judged" and refers to the first report only. It should also cite this one.
3. **[minor]** In section 4, the basis cell of the "All" row repeats its own count.

None of these needs another gate.

## LIMITS THAT GO WITH EVERY SCORE
- Version 1 has no form on 13 rows, so it cannot pass all 117.
- Both mixing rows are "not run" until two codes agree within 0.1%.
- The free-shear branch is set by the start, and other solutions are on record.
- 50 rows are calibration. "Not calibration" does not mean unseen or blind.
- Injection/suction is a first application, not a form declared in advance.
- The section 8 solver checks still have to be passed.

## NOT CHECKED
- No row was solved and no script was run.
- Whether a CPQS or Corenflos row falls in the no-solution band.
- Uniqueness for the sink flow and the mixing layer.
- The other files brought in by the merge (adapter, row runner, inventor and prior-art reports).
- The solver branch beyond the lines that define Re_m.
