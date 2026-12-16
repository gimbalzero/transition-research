# Judge report: D73 rev 2 (DERIVATION), commit 2bc83eaacebf4dfe539346e2a879f45011f0bedd

Stored verbatim.

```
JUDGE REPORT  mode=DERIVATION  item=D73 rev 2  commit=2bc83eaacebf4dfe539346e2a879f45011f0bedd
VERDICT: UNSOUND
F1, F6 and F7 are answered, and F3–F5 are mostly answered. The re-frozen band still has an undefined term at one station and a term described as a "bound" that is not one, one result of the set rule is unmapped, §4 and §10 give two readings of what H1 means, and §10 quotes Case B figures that no committed file contains.

FINDINGS (most serious first)
1. **Case B figures with no committed source (new).** derivations.md:9786 and :9800 say "dŨ_e/dx is −0.077 at −4 against Case A's −0.0024 (D70 rev 3 layout)" and that D70 rev 3 printed the Case B layout.
   - D70 §9.12 (derivations.md:8470–8487) gives layout for Bobke and Coleman C only.
   - A grep of every committed log and report finds neither number.
   - dŨ_e/dx is an input to β, and β selects the stations. So either a Case B quantity was computed off the record, or the citation is wrong. Either way it is undeclared.
   - "Case B has a stronger imposed gradient" also has no committed support. The Coleman data README gives the top-wall Vmax as 0.3962 for Case A and 0.1324 for Case B.
2. **u_stat is undefined at x/Y −4.0** (:9758). The columns start at −4.00 (make_columns.log:4; make_columns.py:22), so there is no Q(x − 0.05) there. Fork:
   - one-sided difference;
   - drop the station;
   - count it UNRESOLVED.
   These readings change the number of resolved stations and the 2/3 count.
3. **u_match is not a bound** (:9754). Half the difference between the two bracketing points does not bound linear-interpolation error. Even for a monotone reference, the error can reach the full difference. The F2 claim "all as bounds" therefore fails for this term.
4. **u_ref has been dropped without saying so.** Rev 1 and Phase A (§3) carried the Re_θ- versus Re_τ-matching term. §10 lists only "0.5" and "2σ" as dropped, and the u_ref drop narrows b. F2 is otherwise answered: every term is traceable, and I found no sign of tuning on a Case B Q.
5. **Two readings of H1.** §4 (:9585) is not marked superseded. Its R1 also requires the excess to be "larger in size than ΔU_I's excess, … growing with β". §10's H1 is Q < −b alone.
   - Reading A (§10 only) and reading B (§4 + §10) can return different verdicts on the same numbers.
6. **The outcome mapping is incomplete** (F4 partly answered). "Neither" (:9779) covers mixes, but if H2 (Q > +b) reaches 2/3 or more, no outcome and no ledger #93 consequence is stated. Two more ambiguities:
   - u_num of the reference is "the same for the reference (linear sum)", but the text does not say which reference points (two per dataset, two datasets) are summed.
   - If no dataset covers the station's Re_τ, the reference itself is undefined (:9754).
   The rest of F4/F5 is answered:
   - no inference about the sign of W;
   - no re-selection after NO VERDICT;
   - the single-flow caveat is stated.
7. **Ledger #93 claims a wider scope** (assumptions.md:212, rev 2). It now reads "on attached APG profiles". Rev 1's "on the APG profiles tested" and its "not general to APG profiles" limitation are both gone. The test is one developing layer.
8. **Residual edge difference (F1 otherwise answered).** One δ₉₉ level is now applied consistently to η, Y, Re_τ and the station exclusion (:9737–9745). The edge velocities behind it still differ:
   - Case B: CRS (3.2) Ũ_e, compared against actual U;
   - Rkein: U_Ω at the 0.2% vorticity threshold;
   - ZPG: the datasets' own δ₉₉.
   The 1%-level edge offsets this leaves are not quantified. Small, but not zero by construction as §10 says.
9. **The band merges sources and H1 has no magnitude.** b sums numerical, statistical and reference terms into one band, and the text does not require each term to be reported per station. H1 predicts a sign class with no magnitude, so a pass tests ledger #93 as an assumption, not a numerical prediction.
10. **F3 is complete except a25.** My search (git grep for read_crs, columns_caseB and Case B) found one more file: wildcard a25_reverse_flow, which reuses a24's Coleman A/B/C bubble stations. It is bubble-region only. cleanslate ASSUMPTIONS.md:841 repeats t12's Case B F1/F2, which is already covered. No file computes S_eq, l_P or a region ΔU on Case B, so Q is blind.

F6: answered. The §8 sentence is withdrawn and the ledger evidence column says "none yet". F7: answered.

Ran:
- `OMP/OPENBLAS/MKL_NUM_THREADS=1 .venv/bin/python tools/verify_logs.py --jobs 2 validation/turbmom_d73_phaseA.py`: OK at 2bc83ea. Rev 2 changed no validation script (git diff 6c2c6c7..2bc83ea --stat).
- git grep / git log -S for Case B exposure and for the dŨ_e/dx figures.
- Read the Coleman and Rkein data READMEs, phaseA.py ref() and lengths(), and a24_common.py:125–128.

WHAT THE ENTRY MAY CLAIM:
- E1–E3 as identities within the construction;
- a reproducing, SEEN Phase A diagnostic;
- a Phase B design whose Q has not been computed on Case B.

WHAT IT MAY NOT CLAIM:
- any Phase B verdict until findings 1–6 are fixed and re-judged;
- the scope "attached APG profiles";
- that b is a sum of bounds.

NOT CHECKED:
- Any Case B quantity, including δ₉₉, β, Re_τ, dŨ_e/dx and whether the stations reach β ≥ 1 (instructed not to).
- Whether U reaches 0.99·Ũ_e on every Case B column.
- The size of the Re_θ/Re_τ matching effect at Case B Re.
- Remote branches other than main.
```
