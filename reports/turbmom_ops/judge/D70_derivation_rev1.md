# Judge DERIVATION on D70 rev 1 (at cd8419f), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D70 rev 1  commit=cd8419f
VERDICT: UNSOUND

Reason: rev 1 fixes findings 1-5, 7 and 9 of my first report and most of 6 and 8. But the new frozen test T2 cannot be run as written. Its verdict rule can never support Z0 or Z1. Its Z_off source does not exist. Its Z0 predictions do not follow from Z0's own definition. Several forks in it are open.

FINDINGS (most serious first)

1. **The verdict rule cannot separate Z0 from Z1 and leaves outcomes undefined** (derivations.md:8266-8281). The table makes Z0 and Z1 differ on one row only (CA-r). Z0 differs from Z2 on four rows and Z1 from Z2 on three.
   - "Supported" needs every other rival to miss at least 2 rows (8273). So neither Z0 nor Z1 can ever be supported. That contradicts 8281: "It can separate Z0, Z1 and Z2 … Z0 and Z1 on CA-r".
   - Suppose Z0 matches 8/8. Then Z1 matches 7/8: Z0 is not supported, and the "none of Z0-Z3" clause does not apply either. No verdict is defined.
   - "At least 7 of the 8 rows that are classified" is a fork. Reading A: 7 matches in absolute terms, so the test cannot pass once 2 rows are UNRESOLVED or indeterminate. Reading B: a 7/8 fraction of whatever rows are classified.

2. **The Z_off source does not exist** (8234-8235). `validation/turbmom_r115_rescore.log` holds APG cells only; grep finds no ZPG or bl_dns row. So E = Δ − Z_off cannot be computed as specified. Rkein's Re_θ of 3000-7700 also sits largely outside any ZPG range, so the end-value hold decides six of the eight rows. That range is not stated.

3. **Z0's all-N row is not derived and conflicts with its definition** (8268, 8127-8129). Z0 says the target carries its own inflow development.
   - Bobke x = 600 lies about 30-32 δ₉₉ downstream of the first committed LES station. I computed this from the `data/apg_bl_dns` npz files, using only x and δ₉₉.
   - RK-r54 and RK-r91 start 4.6 and 6.8 δ₉₉ from the Rkein inflow, and CA-r about 25 δ from its inflow.
   - On distance alone, Z0 should predict D nearest the inflow. The N rests on an unstated premise: a precursor inflow is in equilibrium, while Bobke's start is not. Coleman's inflow "was not checked" (8262), yet CA-r is the only row separating Z0 from Z1.
   - The Rkein README states that β rises from the inlet, so the APG onset coincides with the inflow. A D at RK-r54/r91 is then predicted by Z2 and by an inflow-transient reading of Z0 alike. 8285-8286 asserts otherwise without argument.
   - All-N is also the outcome of any explanation specific to Bobke. Z0 has no positive prediction.

4. **Forks in the measurement:**
   - **Start (8222).** "Principle at local equilibrium on that u" is not what `scorecard._apg_inflow` does: it passes σ and l from the measured mixing length (scorecard.py:272-276). `_apg_inflow` is also Bobke-only, so units, ymax and the 1.3 δ cut must be re-chosen for Rkein (y⁺/U⁺, ν = 1/2000) and Coleman (Y units).
   - **L for Coleman (8225).** The rule uses δ₉₉, but the data give δ₉₉.₅. "0.5 δ before separation" does not say at which station δ is taken.
   - **Table against L rule for CC-r (8260).** The stated Re_θ 4350-7300 does not match the rule. 6 δ₉₉.₅(−4) ≈ 2.36 Y passes the separation limit. The limit near x/Y ≈ −1.8 has Re_θ ≈ 8500, and Re_θ 7300 is at x/Y ≈ −2.5.
   - **Z1 at CA-r.** Z1 needs β ≳ 1. No β is given for the Coleman rows. Ũ_e at x/Y −4 for Case A is 0.998, the same as at the inflow, so the start is near ZPG.
   - **Z2's definition.** "Rising" has no threshold. RK-p179 is labelled plateau, yet β goes 3.15 → 3.28 over its march.
   - **σ_t units.** σ_t is a residual in C_f units but is compared with "points" (8242).

5. **The band is partly derived, not fully.** It is built as follows:
   - The 6-point threshold is set from SEEN Bobke Principle numbers (b1n −15.1 against a ZPG offset of about −5). That is stated, but it is then applied to S-A too.
   - σ_t is a smoothness residual, not a statistical spread. The datasets state none.
   What the band leaves out:
   - The numerical gate (2% of C_f, about 2 points) is not carried into the bands.
   - The near-wall-treatment difference (up to 2.4 points) is not stated.
   - The 3-point indeterminate gap is narrower than these two together.
   - The rivals predict no magnitude, so a weak rising-β row may land between −6 and −3 for reasons the table does not foresee.

6. **Residual text from the first report** (findings 6 and 8 only partly answered):
   - §6 still has "#86 (tested by T1)" (8178).
   - The unnarrowed #87 is at 8179.
   - #89 still includes ν_t, σ and τ̂ as "excluded on paper" (8183).
   - §7 still reads "It must enter the target, through a variable Z" (8191) and "next step … T1" (8192).
   - In the ledger, #89's evidence column still cites a β-blind target for ν_t and σ, and #87's assumption text still says "absent from the local stress profile".
   - The title still says "(ii) history". 8122 duplicates a sentence.

7. **The exposure declaration is incomplete** (8205). Other lines ran sketches on the Coleman bubbles: wildcard a20, a22, a25, d3; nonlocal i22; cleanslate t12. They are stress and structure diagnostics, not Principle or S-A C_f marches, so I found no committed T2 outcome. Two further points:
   - cases.csv, which the author read, also carries u_τ and U_e.
   - β embeds u_τ.

**Previous findings, status:**
- 1-4: answered by withdrawing T1.
- 5: answered with bracketed notes.
- 6 and 8: answered in §4 and §5, not in §6, §7 or the ledger.
- 7: answered (Z0 added, S-A shared, Z1 local).
- 9: numbers corrected (−2.1…+3.8; 6.7-41.1, also in #88); the missing resolution check is declared.

**Data rows exist:**
- Rkein: profiles at x 54, 91.125, 178.875, 243.125, 464.25 and 518.875; evolution.csv over x 0-800.
- Coleman A and C: surface files; columns start at x/Y −4.0 (A at −3.998).

WHAT THE RESULT MAY CLAIM:
- E1-E3 as algebra.
- Family A excluded at screen grade, SEEN.
- An l-lag toward the Principle excluded on paper, given D69 and R48.
- The x = 600 deficit is shared with S-A.

WHAT IT MAY NOT CLAIM:
- That T2 separates Z0 from Z1.
- That an all-N outcome supports Z0 specifically.
- That Rkein rising-β rows separate Z2 from inflow transients.
- That ν_t or σ lags are excluded.
- That Z is history or a single state variable.

NOT CHECKED:
- Coleman's inflow generation; the primary papers.
- Other branches beyond a grep for scripts reading the Rkein or Coleman surface files.
- I computed no T2 outcome and no target C_f.
- I did not re-run turbmom_d70_apriori.py: unchanged since my report, which recorded OK.
