# Judge, DERIVATION mode: D41 (commit 045ee9b), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D41  commit=045ee9b

VERDICT: SOUND WITH LIMITS

The scoped negative is supported by the log (no examined single-constant outer form holds across ZPG Re, APG and the families). Several labels and the "what sets the length" answer claim more than the log or the equations give. Nothing is frozen, so no prediction is at risk.

What I ran and read:
- `tools/verify_logs.py --jobs 2 validation/turbmom_d41_outer_length.py` returned OK; the log reproduces.
- I checked every number in §5 and §6 against the log; they match apart from the items below.
- I re-derived E1–E5 by hand.
- The D41 commit touches five files only; no data file changed.
- Line numbers refer to `reports/turbmom_derivations.md` unless a file is named.

FINDINGS (most serious first)

1. **A29 "holds" is not earned and contradicts §6 (line 2534; ledger row 29).**
   - Bobke: a1 ratio 0.92–1.00, median 0.966. That is 0.93 in ν_t at the median and 0.85 at the minimum (ν_t ∝ a1²).
   - Kitsios β 1 (DNS): a1^1.5 is 0.90–0.94 at all three heights (log 98–100). At η 0.5 it equals the whole net shortening of l, since L_ε 0.955 × ε/P 1.06 ≈ 1.01. At η 0.3 and 0.7 it is the largest shortening factor.
   - So "the energy route moves the question to L_ε" (line 2535) is not what the held-out rows show.
   - A26 is called "strained" for an 11% ν_t offset, while A29 "holds" at 7–10% in the same units. The only bar the entry states is 5% (line 2593), and A29 misses it.
   - The scope line 2590 ("A29 holds to about 4%") leans on this label.
   - The mix of resolved LES k with a DNS ZPG reference is not discussed.

2. **The "mechanism" is the E2 identity restated, not a mechanism (lines 2524–2527, 2567–2575; ledger row 15).**
   - N̄ = I_τ/D_m holds for any closure. It does not say why D_m grows nearly as much as I_τ; that is the open closure question (the entry's own E4).
   - "The momentum balance puts about 40% more stress into the band" is the LES −uv integral normalised by each profile's own peak stress: the wall value in ZPG and an outer peak in APG. It is a shape statement, partly by construction. The script never evaluates the momentum integral of E1.
   - "Answer from the equations and the data" is overstated. By E1, "ν_t is scale-set and S steepens" and "l shortens" are the same information.
   - ν_t/(u_m δ99) is not invariant either: it is off by −11% systematically. A27 is more invariant in APG by the entry's own raw metric (0.075 against 0.102).
   - "Not because a front or a surface moves inward" (line 2574) repeats a claim the D40 judge ruled out (`reports/turbmom_ops/judge/D40_derivation.md` lines 44, 75). D41 measures no interface.
   - "R61's parabola for any Y" (line 2574) is not tested here. The script uses the station c_eff and per-height constants only.

3. **The measurement spread is never stated.**
   - §5 gives only the smoothing spread (≤ 1.1%), and only for the boundary-layer N. D40 recorded the LES spread as unknown; D41 drops that statement.
   - Three δ99 conventions are mixed: the Schlatter file's own value, the Bobke database value (definition not in the data README), and Kitsios at 0.99 of max U. N scales as 1/δ99 and is read at η δ99.
   - The 5% bar (line 2593) has no committed source and was not declared before the tables.
   - The broken/strained boundary is therefore post hoc. A26 "strained" is defensible because the offset has the same sign in 25 LES stations and in the Kitsios DNS, but its size (−6% in l) is about twice the ±3% sensitivity used in the D40 review.

4. **"One N would cap the principle on 60–73%" holds in direction, but the figure is built on a mixed quantity (line 2559, log 191–201).**
   - The script forms l_principle² × S_DNS / h, not the principle's own ν_t.
   - From the log, the principle's own values (ν_t = l√τ) are about 0.080 / 0.091 / 0.071 at η 0.3 / 0.5 / 0.7, the same for channel and pipe.
   - The quoted pipe values 0.112–0.128 and the 69–73% are inflated by the pipe's larger DNS shear. "The principle's own ν_t" is mislabelled.
   - The cap still binds at η 0.3–0.7 (about 60% of η ≥ 0.2), marginally at 0.7 (0.071 against 0.0698).
   - Unstated premises: min-type blending, the η 0.5 value of N used flat with no Γ, and the range starting at η 0.2, below A26's stated range.

5. **A31 "broken" is supported; "decisive" is not.**
   - The wall-flow spread of N is 1.34×, and channel/pipe is 1.13–1.30.
   - Within-family scatter is not monotone in Re and reaches 1.10× (channel) and 1.14× (pipe). The unpaired minimum ratio is 1.07.
   - The fourth pair is not matched in Re (4179 against 6008).
   - §8 admits the DNS spread is not separated, yet §5 calls the pair comparison decisive.
   - No processing-spread check was run for channel or pipe.

6. **A27 "broken across ZPG Re and families" is unscoped.**
   - The ZPG data cover Re_τ 250–1270 only. All three scalings flatten above Re_τ ≈ 1000 (log 13–17), so the drift is a low-Re effect, which is A27's own expected failure.
   - The 4.2× figure uses α_gen, the author's extension of Clauser to ducts and free flows, and includes the synthesised profiles that line 2562 calls "formula-level only". The wall-flow figure is 2.1×.
   - The claim that A27 is "closest in APG" rests on the raw ratios. Under norm its medians are +13 / +7 / +5%, comparable in size to A26's.

7. **The exact results are algebraically correct, but conditions are missing.**
   - E1: the stress integral needs u_x (stream development, not "a given profile") and the boundary-layer approximation with normal-stress terms dropped.
   - E2: the sympy check is a tautology. The identity concerns the shear-weighted band mean only and needs S of one sign, while A26 is tested pointwise. The "Perry–Schofield" equivalence comes from a source that was named only.
   - E3: exact only with P ≡ −uv S. The ZPG rows use the budget P (1–3% off), mixed with −uv S for Kitsios.
   - E4: this is asymptotic similarity, not exact.
   - E5: correct for linear zeros. The inference holds for ν_t = l²|S| closures only.
   - The header "each checked in the script" (line 2444) is false for E1 and E4.

8. **Smaller overstatements.**
   - "At every station, the same at η 0.3–0.7" (line 2517): the maxima are 0.99 / 0.95 / 1.00 raw and 1.01 / 1.00 / 1.00 norm.
   - "On every … profile examined" (line 2570) omits Kitsios β 39.
   - "+5%" should be +6% (log 40).
   - A30 "holds to η 0.7" rests on one ratio where γ has dropped only 27%.
   - "One N / no constant added" (line 2479): the tests use three per-height values per form.

9. **SEEN is adequate for a non-blind negative, with two limits.**
   - "Read after Parts 2–6" and the scratch quick screen cannot be verified from a single commit and count for nothing.
   - "Kitsios held out from every D41 choice" is weaker than it reads: D40 had already shown its l/δ99, and R82 had already tested the Clauser form on these flows.

10. **Citations.** Clauser 1956, Cebeci–Smith 1974 and Prandtl 1942 are registered with "details? doi?" in `reports/turbmom_ops/papers.md`. No source was read, so the α range and the attributions are unverified.

Rulings on the remaining questions:
- The data-only diagnostics are correctly labelled as assumption tests (line 2483, script docstring).
- The reasons for freezing nothing are honest and narrow enough, apart from the unsourced 5% bar.

REQUIRED FIXES BEFORE MERGE
- Relabel A29 with its ν_t-unit size and the Kitsios split, and drop "moves the question to L_ε".
- Reword §5/§6 and ledger row 15 from "mechanism" and "answer" to "E2 decomposition". Withdraw "not because a front…" and "for any Y".
- State that the LES/DNS spread and the δ99 conventions are unknown, and give the source of the 5% bar.
- Correct the Part 6 "principle's own ν_t" label and the 60–73% figure, or state its premises.
- Scope A27 (Re_τ ≤ 1270; α_gen is the author's extension).
- Soften "decisive" for channel/pipe.
- Fix the items in finding 8 and the "each checked" header.

WHAT THE RESULT MAY CLAIM
- On fixed profiles, with constants from ZPG Re_θ 2001, none of A26–A28 stays within about 5% across ZPG Re_τ 250–1270 and APG β ≤ 4.3.
- A28 is long by 15–34% (median) at η 0.5–0.7.
- A26 and A27 err in opposite directions by about 10%.
- N differs between channel and pipe by about 1.2×.
- A flat BL-calibrated cap would bind in the duct core.

WHAT IT MAY NOT CLAIM
- A mechanism, or an answer "from the equations", for the APG shortening.
- That no front moves, or that no Y works.
- That A29 holds.
- That A27 fails at high Re.
- The 60–73% figure as the principle's own.
- Anything near separation (β 39), about a march, or as evidence for a law.

NOT CHECKED
- Literature content.
- The R82/R84 numbers beyond the grep hits.
- The loaders in `turbmom_unify_invariant.py` and the D40 station functions.
- Free-shear profile construction.
- Norm-based |log| rankings (would need a new script).
- pytest and `check_agent_setup.py`.

Parent note: SOUND WITH LIMITS; required fixes sent to the D41 session. Two points the parent takes from the report for the next step: the a1 (stress/energy) ratio carries most of the APG shortening on the held-out DNS (finding 1), so the energy route is not closed; and the low-Re drift of all three scalings flattens above Re_tau about 1000 (finding 6), so a high-Re ZPG and APG data set is needed before any outer form is called broken on Reynolds-number grounds.

Parent note, 07:25 UTC: the revision (cd8de6a) is limited to the judge's items; the parent checked them against the list and merged without a second full review.
