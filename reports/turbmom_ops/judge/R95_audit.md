# Judge report: Result 95, audit

Run by a fresh-context agent following `.claude/agents/turbmom-judge.md` (the named agent type was not yet loadable
in the parent session). Report as returned, unedited.

```
JUDGE REPORT  mode=AUDIT  result=95  commit=a5e9321
VERDICT: UPHELD WITH LIMITS
The frozen criterion is met as written and reproduces, but the pass at Re_θ 15000 is smaller than the spread between the committed wall-shear relations and depends on which of the two relations named in the reservation was taken as primary.

FINDINGS (most serious first)

1. The pass margin is not distinguishable at Re_θ 15000, and is thin elsewhere.
   - D24 C_f is −1.19 / −0.48 / +0.16% against a ±1.5% band (`validation/turbmom_r95_bl_d24.log`), so the margin at 15000 is 0.31 points.
   - The reservation (035ea39, task item 1) named "Österlund 1999 / Nagib–Chauhan–Monkewitz 2007" as candidate primaries. The author chose NCM in 6288d34; it is the lowest of the three relations (`data/bl_zpg_oilfilm_nagib2007/README.md`, "all above the primary").
   - Against Österlund eq. 3.50 I get −1.508% at 15000 (the log prints −1.50), which is outside ±1.5%, so 2/3.
   - Against the c_f values in the 70 KTH data files (`osterlund_cases.csv`), which I computed as +0.71 to +0.77% above the primary, D24 is about −1.9% at 15000 and −1.2% at 27000. The README's spread table lists only the +0.3% of eq. 3.50, not this +0.7%.
   - Against HRTF it is −1.72 / −1.74% at 15000; HRTF's own band is 3%.
   - The known difference between the two near-wall treatments (up to 2.4 points, R94) exceeds every margin, and only treatment W was run.
   - The ±3% reading and H (−0.7%, facility spread ±0.5–0.7%, band ±2%) pass with real margin.

2. The freeze order holds by commit order only, and the choices were made with Result 94 known.
   - Reservation 035ea39 (20:39), target and readings 6288d34 (20:45), scripts and logs together c8f5602 (20:53), factor log e6b04bb, write-up 5793fac. I found no change to the statement, bands, stations, grids or pairs after 6288d34.
   - The primary relation, the ±1.5% band and the H target were chosen by the author after Result 94's D24 numbers (−1.8% at Re_θ 4061, rising) were known.
   - The H target is the author's own one-constant fit, not a published relation. This is declared in the README and write-up.
   - The committed expectation was NOT CONFIRMED, which argues against a biased choice.
   - "Before any march" cannot be verified beyond commit order: a march takes 1–2.5 minutes and the scripts were first committed with their logs.

3. The verdict recomputes. D24 on grid C gives C_f 3/3 inside ±1.5% and H 3/3 inside ±2%; grids A and B give the same counts. Every table, index and factor-scan number I checked matches the logs, including the per-e-fold rates and the 3.3-point rise.

4. It reproduces. `python3 tools/verify_logs.py --jobs 2` on the four r95 scripts at a5e9321 returned OK for all four in the pinned environment.
   - Its tolerance is 0.1 absolute, which is below the 0.31 margin.
   - Grid agreement is at most 0.085% and step agreement at most 0.005%; first-point y+ is at most 0.012; the Picard maximum is 27 against a cap of 80.
   - `src/turbmom/klwidth.py` and `cpflow.py` changed after R95, and the logs still reproduce.

5. There is no baseline. R95 has no k-omega, Spalart-Allmaras or mixing-length row at Re_θ 4000–50000. Committed baselines exist only for ZPG at Re_θ 1007–4061 (`reports/turbmom_results/scorecard.md` line 93).

6. Regression rows are missing.
   - The scorecard and held-out set were not run. This is declared in Diagnosis 6, but the brief requires the held-out set after a decisive pass.
   - No duct row is shown for the 0.707 length in treatment W. The write-up itself says ducts need 1.2 W there (ratio 0.59) and that 0.707 W ducts are "5–8% fast".
   - At Re_θ 4000 and 8000 D24 is −3.17 and −2.08%, outside ±1.5%. At the DNS stations it is −9.8 to −1.8%.

7. Overclaims.
   - Diagnosis 3 says "The outer length at high Re is the mixing layer's". This rests on a post hoc scan with step 0.05 at two stations. The log shows about 2.3 points of C_f per 0.05 in f, so target spread plus treatment difference spans roughly f 0.65–0.75.
   - The needed f moved from 0.80 at low Re to 0.70 here, and the error still rises about 1 point per e-fold. "Settles" in the title holds only by the under-1-point rule (+0.65).
   - The findings bullet gives "Re_τ about 4600–15000". This is in no R95 log, despite the heading "every number is from the committed logs".
   - The plan index says H "within 0.7%"; the log maximum is 0.73.

8. Ingredient count is unchanged from Result 94: the factor 0.707 on T for both lengths, `eps_cap` 1, treatment W. Nothing is new. The length factor is specific to the boundary layer (ducts need 1.2 in the same treatment), so it is a flow-specific choice.

WHAT THE RESULT MAY CLAIM: On the criterion committed before the logs, with the NCM fit as target, the treatment-W boundary layer with (0.707T, 0.707T) is within 1.2% on C_f and 0.8% on H at Re_θ 15000–50000, grid-converged and reproducible. D7 and D23 are 6.5–10% high. The steep C_f drift of Result 94 ends near Re_θ 4000–8000.

WHAT IT MAY NOT CLAIM:
- That 0.707 is distinguished from neighbouring factors (about 0.67–0.74).
- A pass at Re_θ 15000 independent of the target relation.
- An asymptote, or any validity above Re_θ 50000.
- A result that holds in the other near-wall treatment.
- One length for wall flows, since ducts differ.
- Any improvement over standard models.
- "Derived" or "predicted": the factor was carried over after low-Re boundary-layer data were seen.

NOT CHECKED:
- The NCM constants (0.384, 4.127) and the 1.5% accuracy against the original paper: it was not obtained, and the README reads them from an arXiv reproduction.
- `osterlund_cases.csv` against the gitignored download.
- pytest.
- The Result 94 duct numbers quoted in the write-up.
- Whether any march ran before 6288d34.
- The exact unrounded model values: my alternative-target figures come from the two-decimal log values.
```

## Parent's reply

Accepted in full. Result 95 is now cited as "upheld with limits": the factor is 0.67–0.74, not 0.707; the pass at
Re_θ 15000 depends on the target relation; there is no baseline and no duct row. Follow-ups: baseline rows at
Re_θ 15000–50000 and the corrected wording go into the scorecard work; the "Re_τ about 4600–15000" figure in the
findings bullet is removed until a log supports it.
