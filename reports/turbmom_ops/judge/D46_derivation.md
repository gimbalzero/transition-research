# Judge reports: D46 (derivation)

Stored verbatim. The second-opinion judge must not read this file before writing its own report.

## Report 1 (at eb2b436, 2026-12-11)

JUDGE REPORT  mode=DERIVATION  item=D46  commit=eb2b436 (revised entry, line/nonlocal; I also read 41ca3c4. The check script and log did not change between the two commits)
VERDICT: SOUND WITH LIMITS
The reduction's algebra is right and the scorer maps onto it correctly. But several statements say more than their steps carry, one data spread is understated, and the blind prediction is a weak check whose band is the measurement band, not a prediction.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d46_wake_jet_reduction.py` in a scratch clone at eb2b436, single-threaded BLAS. Result: OK. I re-derived the steps by hand and recomputed the Gaussian ratio three ways.

FINDINGS (most serious first)
 1. vRH spread understated (item 6, A2). The temporal-jet S values are 0.0715 and 0.0711. data/plane_jet_temporal/README.md says the db/dt route for vRH gives S = 0.094 or 0.187, depending on how the flux is normalised. 0.0715 comes only from the momentum balance on digitised u'v', which is the E2 identity itself. The "3% between definitions" (R79.md:131) holds for Cimarelli only. So the ±5% measurement spread is not supported for vRH, and the 0.65-0.71 range must carry this caveat.
 2. The band contradicts the narrowed class (item 6). The prediction now excludes forced flows. But the band's upper edge, 0.105, is MRE's weakly forced DNS, which had 2-D disturbances added (data/plane_wake_moser1998/README:17). Its lower edge, 0.060, is itself an unforced temporal wake. Also, "broadband turbulence without imposed 2-D forcing" has no operational test, so two readers could disagree on whether a given DNS qualifies.
 3. Merged band (item 6). "Prediction uncertainty: the band itself" is the measurement band used again as the prediction. The prediction is not a single number with an uncertainty derived from A1/A2. The entry itself calls the test weak and says it checks A2, not a law. Agreed: it cannot be cited as evidence for D46's reduction.
 4. E1 states more than it shows (item 3).
    (a) "Holds for the instantaneous NS, so for every statistic" means the equations are the same, not the statistics. Statistics match only if the initial ensembles match, and Ghosal & Rogers (cited in item 1) find non-unique self-similar states. "They are one problem" and "E1 makes the two classes one" (item 6) must say "one equation set; the attractor may depend on initial state". This applies equally to a closure with history or with several similarity solutions.
    (b) "At any deficit" is true but empty: U_∞ drops out of the temporal problem altogether. Everything about deficit is in E3.
    (c) R1 and R2 (Galilean invariance and reflection symmetry of the closure) are cited at line 3980 but defined nowhere and missing from the assumption table.
    (d) The script's E1 check is circular: it builds eq_jet by substituting the mapped fields and checks that the sum is zero, for the mean momentum only.
 5. The scorer's wake row is linearised by construction (E3, A1). Not stated. The row the ratio uses, S:plane_wake (scorecard.py:944), comes from sigma.similarity with w = ξf (sigma.py:1087, 1146). That is already the temporal/linearised equation. For the scored row, S_wake = S_T of the closure's similarity form exactly, with no O(U_s/U_∞) correction. The O(ε) argument applies only to S:wake_march, which the ratio row does not use. In E3 itself the "derivation" consists only of print statements. I re-derived the orders by hand and they are correct: -w∂w/∂x and V∂w/∂y ~ w²/x, against U_∞w/x.
 6. Where 0.55 comes from (item 5). The 0.55 is 0.060/0.110 = 0.545, rounded (R55.md:16). It is a quotient of the extremes of two independent bands, not a measured ratio, and the entry should say so. Any closure inside both S bands passes the ratio row automatically, except in the sliver 0.545-0.55. So "equivalent to ... with both S in their own bands" (item 3, Consequence) is close to redundant. The ratio row adds information only through its independence from the constant (uniform ν_t gives 0.446 for any c; I verified the closed forms: S_jet = 4artanh²(1/√2)c, S_T = 2ln2·c).
 7. A1's "Why" claims too much. It says A1 is "true of every ... model written in Galilean-invariant form". But a length tied to a virtual origin is Galilean invariant, and the table's own "fails" column excludes it. Membership is checkable only by an explicit procedure: substitute x = U_∞t and U = U_∞ - w into the closure's spatial far-wake equations and show the remainder is O(ε). That procedure is not written down.
 8. Mislabelled number (item 5 and script). The check calls 0.393 a "least-squares" Gaussian ratio, but it is a ratio of integrals. The true least-squares ratio is 0.408; the ratio of peaks is 0.436. The "1.2-1.8×" reading depends on this weighting choice (about 10%).
 9. Blindness and citations. The test candidates are not identifiable: papers.md:78 lists da Silva & Pereira 2008 as "details? doi?", and papers.md:274 lists "Watanabe et al." as "details?". The dSP U and e^1/2 overlay profiles are committed (vrh2014_fig4_overlays.csv, 14 rows) but are not listed in SEEN. From those profiles alone S cannot be read, so blindness holds for S. The narrowing after reading Ghosal & Rogers is declared, which is acceptable.

Required fixes: findings 1, 2, 4(a)-(c), 5, 6, 7, 8 as stated; full citations for the candidates (finding 9); and either a prediction stated separately from the measurement band, or a statement that item 6 is a data check, not a prediction.

WHAT THE ENTRY MAY CLAIM:
- For closures obeying R1, R2 and A1, the scored wake/plane-jet row equals S_T(closure)/S_spatial-jet(closure) against the conventional band 0.55-1.05.
- Uniform ν_t gives 0.446 for any c.
- At low Re_λ, with the vRH normalisation caveat, R79's momentum-balance S values put the temporal jets inside the wake band.

WHAT IT MAY NOT CLAIM:
- That temporal wakes and temporal jets share statistics or spreading rates.
- That 0.55 is a measured physical bound.
- Any impossibility for any class (item iii is open).
- That item 6 tests the reduction.
- That A1 holds for every Galilean-invariant model.

NOT CHECKED:
- D45's bound below 1/2 (not in this entry's scope).
- The Ghosal & Rogers β → S conversion (approximate; I did not read the PDF).
- Whether the R79 jets meet the "broadband, unforced" definition (their initial conditions are not stated in the committed files I read).
- E4 beyond the committed finite-difference check on a Gaussian.

Paths: /tmp/claude-0/s/755704392552/scratchpad/clone/reports/turbmom_derivations.md (D46 at line ~3950), /tmp/claude-0/s/755704392552/scratchpad/clone/validation/turbmom_d46_wake_jet_reduction.py


---

## Parent note (2026-12-11, at 16dccab)

The lead applied the required fixes at d354a72 (head of line/nonlocal 16dccab). The parent replayed `turbmom_d46_wake_jet_reduction` in a fresh worktree at 16dccab with pinned packages (OK), spot-checked the entry against the report's list (item 6 headed "Prediction: none"; "one equation set"; R1 and R2 in the assumption table; 0.55 stated as a quotient of band extremes; 0.393 labelled a ratio of integrals with 0.408 and 0.436 added; the scored wake row stated as the linearised equation; the vRH caveat; a "May not be read as" paragraph) and merged. Not re-judged. One addition the judge did not check: the conversion of Ghosal & Rogers' beta to S (S_T about beta/2) is the lead's approximation. Second opinion pending.
