JUDGE REPORT  mode=DERIVATION  item=D82 (rev2)  commit=26923ab (re-freeze 7718854, values 66cf57d; checkout /tmp/claude-0/s/755704392552/scratchpad/hc)
VERDICT: SOUND WITH LIMITS. This depends on the owner's ruling on fix 1, and three text fixes listed at the end are still owed.
Reason: fixes 2-6 are in place and the numbers reproduce. But the edge of P82r that can actually fail was set by a value-informed term, and almost nothing remains of the test's power to falsify, as the author admits.

FINDINGS
 1. **Fix 4: P82r can fail, barely, and only on one side.** Band [0.2176, 0.2820] (derivations.md §11 values; log R1).
    - Committed readings: validation/turbmom_d5_width_length.log:3 and :6 give a₁ = 0.239 at Re_τ 2004 and 0.223 at Re_τ 4179. No committed channel number comes near the upper edge, so only the Re 4200 reading against the lower edge can fail, and that point sits 0.005 inside.
    - That lower edge comes from term (iii), the late window of C128W, St 14-28, √β* 0.2176. The author knew this value at the freeze (§11 quotes "C128W late values near 0.21-0.23").
    - With terms (i) and (ii) only, u = 0.0222 (St 4-12 gives 0.2720) and the lower edge would be 0.2276, which is above the committed 0.223.
    - So the term that decides the outcome was adopted after both its value and the target's neighbourhood were known. It is declared value-informed (§11 fix 2), and rev1 finding 2 itself called for it. It is not hidden, but the outcome is close to settled. §11 says so ("little power; stated, not hidden").
    - m = 0 with the missing term named, and r kept separate: done as required.
 2. **High-Re limit not stated.** The law gives a log-layer −uv/k that does not depend on Re. The committed rows fall monotonically with Re: channel 0.256, 0.239, 0.223 at Re_τ 934, 2004, 4179. Pipe at Re_τ 12031 gives 0.216 at y/h 0.1, already below the band (d5 log:8). §11 reports r but never says that a constant cannot follow this trend. A pass at Re_τ 2000-4200 says nothing at higher Re.
 3. **Window rule.** It is value-informed, and that is declared. Taking St_a = 4 as the lowest start matters only for the upper edge: my probe on a scratch copy of the committed script gives St 1-12 at 0.2871 and St 2-12 at 0.2861, both above 0.2820. The upper edge cannot be reached by any committed target, so this does not change P82r.
 4. **Freeze order.** In git the order is correct: 7718854 at 03:38:36 carries no new value (grep for 0.032, 0.2176, 0.282 and 0.0151 finds none); 66cf57d follows at 03:39:01. A gap of 25 s cannot show that the values were not computed before the freeze commit. In any case, the term that sets the outcome was known, see finding 1.
 5. **Fix 1 labelling.** §11 marks every "measured" label contested and withdraws "supersedes". Some text still states it without a qualifier:
    - The header of D82 still reads "Outcome on paper: α, β* and σ can be **measured**" (after "Earlier:", which is ambiguous).
    - The tables in §§1-10 still mark α and σ "**measured**".
    - The note in drafts/d82_host_constants.json still says "beta*, alpha, sigma … (registered measured)", which contradicts its own entries.
    - The `class` field is still "measured" for a₁, Sk/ε and β*; only the `source` text carries CONTESTED. tools/constants.py does not read drafts/, so none of this reaches the public summary.
 6. **Fixes 3, 5 and 6 are applied.**
    - SEEN now lists d5 log lines 3 and 6, R08:6 and derivations.md:185, and states "P82 is not blind". The pipe rows of the same file, lines 7-12, are not listed.
    - α and σ are relabelled chosen and inherit n.
    - A82.8 and A82.9 are in the table and in D82.json. The statement that the maps for α and σ rest on A82.2 has been added.
 7. **Reproduces.** I ran `verify_logs.py --jobs 1 validation/turbmom_d82_host_constants.py` at one core with nice and got OK. The R1 lines match the code.

WHAT THE ENTRY MAY CLAIM: the exact algebra E82.1-E82.5. The window drift limits β* from uniform shear to about ±24%. P82r is a consistency check with a stated fail rule.

WHAT IT MAY NOT CLAIM: that β*, α or σ are measured, non-fitted or derived, until the owner rules. That P82r is blind, or that a pass is evidence for A82.5. That the log-layer a₁ is Re-independent, or that the result holds above Re_τ 4200. That P82r discriminates anything beyond the known fact that β* = 0.09 gives a₁,log = 0.30.

REQUIRED FIXES (text only, before P82r is evaluated)
 1. Mark the D82 header sentence and the §§1-10 "measured" cells as superseded or contested. Remove "(registered measured)" from the registry note.
 2. State in §11 that the lower edge of P82r is set by term (iii), and that without it the committed Re 4200 reading would fall outside the band.
 3. State the high-Re limit: the committed data give a Re trend that a constant prediction cannot follow (pipe Re_τ 12031: 0.216).

NOT CHECKED: the channel target files (not opened, deliberately); the Mach number of Sarkar HOM24; the owner's ruling on fix 1.
