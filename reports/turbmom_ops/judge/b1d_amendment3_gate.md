# Judge GATE: B1D amendment 3 (1-D separated)

JUDGE REPORT  mode=GATE  item=B1D amendment 3 (`benchmark_1d_design.md` section 20)  commit=9bf9902
VERDICT: **NOT FROZEN** (mode wording: NOT TESTABLE as written)

One-sentence reason: scoring 1-D rows on 1-D solves is sound for most rows, but section 20 leaves verdict-changing forks open, leaves standing clauses that contradict it, and does not disclose that committed 1-D numbers already show k-ω rows turning from fail to pass.

"Design" below means `reports/turbmom_ops/benchmark_1d_design.md`.

## Is every one of the 108 rows an ODE?

102 rows: yes. The 6 F8 rows: only conditionally.

| Rows | ODE? | Note |
|---|---|---|
| F1 (35), Couette (6) | yes | |
| Couette-Poiseuille (18) | yes | Cheng (2 rows) also needs an unknown angle fixed by zero bottom friction |
| Rotating channel (12) | yes | the relative or absolute frame must be fixed (finding 3) |
| Rotating pipe (5) | yes, a coupled U_z(r), U_θ(r) system | the frame must be fixed (finding 3) |
| Curved channel (10) | yes, in r | the 1-D model has no Dean cells; the reference averages them |
| F4 (2) | yes | constant V dU/dy term |
| F5 (7) | yes | ΔU⁺ extraction is undefined (finding 4) |
| F6 (7) | yes, momentum plus energy | gas and forcing choices are open (finding 5) |
| **F8 sink flow (6)** | **conditional** | the flow develops in x; it is an ODE only in similarity variables |

**F8, my derivation.**
- Take U_e = Q/s, with s the distance to the sink. Similarity needs k ∝ s⁻² and ω ∝ s⁻², so both rise downstream.
- In the free stream, with shear-only (boundary-layer) production, the equations are U dω/dx = −βω² and U dk/dx = −β*kω. Both make k and ω fall.
- So the only similarity free stream is k = ω = 0. Section 6 instead prescribes nonzero k_∞ and μ_t,∞/μ = 0.009 "at the inflow".
- For k-ω and SST, the ODE that A3.1 claims therefore does not exist with the frozen settings. S-A with constant ν̃_∞ = 3ν is compatible.
- A3.1's phrase "each is an ordinary differential equation across the layer" is overstated for F8.

## FINDINGS (most serious first)

**1. Undisclosed verdict change.** A3.2 removes the rule under which SU2 k-ω rows score "unconverged = fail".
- I recomputed every F1 and F2 row from the run files on `origin/claude/b1d-su2-f1f2f6` (2b86a5b, 17:45 UTC, before 9bf9902 at 20:14).
- Under the A1.1/A2.2 rules, passes out of 59 are: S-A 11, k-ω 0, SST 3.
- Another 13 k-ω and 5 SST rows have a finest-grid value inside the band but are unconverged.
- Committed 1-D spectral values (`data/dedalus_wall1d/results.csv`) put 7 k-ω rows inside the band. All 7 are "unconverged" in SU2:

| k-ω row | error | band |
|---|---|---|
| channel Re 547 | −0.38% | 0.5% |
| channel Re 934 | −0.31% | 0.5% |
| channel Re 2004 | +0.09% | 0.5% |
| pipe Re 12055 | −0.19% | 0.5% |
| open channel Re 1996 | −0.50% (at the edge) | 0.5% |
| open channel Re 3009 | +0.11% | 0.5% |
| open channel Re 6010 | −0.13% | 0.5% |

- These use the Dedalus run's Re_τ (550 for the 547 row), and k-ω without the k-production limiter.
- The switch is physically defensible, because the SU2 numbers are not grid-settled. It raises a reference column, not ours. It must still be stated.

**2. The "Known when this was written" paragraph is inaccurate.**
- It says "partial results for other F1 and F2 flows". The branch holds results for all 59 F1 and F2 rows, for all three models.
- It says SU2 values for "the supersonic flows" are known. I found no committed F6 run on that branch, so that knowledge is not auditable.
- It omits the Dedalus 1-D values, which are the scored quantity itself for S-A (without f_t2) and k-ω on 23 rows: channel, pipe U_b⁺, open channel and Couette.

**3. The rotating-frame decision was sent to this amendment and is missing.**
- `b1d/prior_art_sa_rotating_frame.md` ends "Goes to the judge in amendment 3". Strategy review 26 says the same. Section 20 never mentions it.
- The recorded decision covers plain S-A, SA-R and the side column. It does not address SST-Vm, which also uses vorticity, or the rotating pipe.
- Fork: relative-frame vorticity gives the non-rotating mean flow. Inertial vorticity adds 2Ω to S-A and SST production. The branch smoke changed U_b by +33% between the two forms of the S-A correction.
- Affected: 17 rows. I did not show that a pass/fail flips.

**4. Rough-channel ΔU⁺ has no extraction rule (2 rows).**
- `rows.json` defines ΔU⁺ relative to ln(y⁺)/0.4 + 5.2.
- Reading A subtracts the rough profile from that log law. Reading B subtracts it from the model's own smooth profile. No evaluation height is given.
- For a model with κ = 0.41 and B = 5.0, the two baselines differ by about 0.5 at y⁺ = 150. The band is 0.3, so the reading can decide the row.

**5. F6 settings are not fixed (7 rows, 1% band).**
- The SU2 helper recorded them as "not fixed by the design" (branch `STATE.md`, D5).
- Reading A (SU2 driver): Sutherland viscosity, T_w = 300 K, channel Pr 0.72, force per unit mass.
- Reading B (`src/turbmom/compressible.py`, `solve_full`): μ ∝ T^0.76, Pr 0.71, uniform force per volume.
- The variable-density form of the turbulence diffusion terms is also unstated.

**6. "The 1-D solution" is assumed unique.**
- The branch records that full-channel SST at Re_τ 547 reached two steady states, 18.669 and 18.547 (D6). They are 0.7% apart; the band is 0.5%.
- D8 (branch only) scores such rows "unconverged". Section 20 has no rule on symmetry, starting state or multiple solutions, so two implementers can report different verdicts.

**7. Conflicts with clauses it does not name.**
- **A2.3 and section 19:** rotating pipe, curved channel and F8 may not run before their own setup gates. Section 20 is silent; 21 rows are affected.
- **A2.3, section 6 and section 7:** k-ω roughness rows are "reported only, never scored" or in-house only. A3.7 makes them scoreable without superseding those lines.
- **A2.2 and A2.4:** the tolerance and the generated headline label are not marked superseded for the 1-D set.
- **A1.3 and R3:** B1D is never called "complete". A3.6 defines "Benchmark complete" and "Our rule complete in 1-D".
- **Section 9 item 8:** our rules wait for the owner's word. A3.6 schedules our rule "after the reference columns".
- **`goal.md`:80 and :173** still say SU2 scores every row and that B1D is scored in SU2.

**8. A3.4 is not decidable as written.**
- "Settled" has no criterion.
- No outcome is given when a second code exists and disagrees by more than 0.5%.
- "At least one case per flow" does not say whether that is per model.
- The named Dedalus script covers four flows, has no SST, uses S-A without f_t2, and uses k-ω without the limiter. Most flow and model pairs would therefore be "single-code".
- The 0.5% agreement level equals the full band on the 0.5% rows, so it cannot certify a near-edge pass.

**9. A3.6 has two different finish lines.**
- "Benchmark complete" requires F7 and F5-transitional. "Our rule complete in 1-D" means "every 1-D row", which today is 108 rows without free shear.
- Reading A checks the rule off without any jet, wake or mixing layer. Reading B does not.
- "The frozen rule" is not named by version.

**10. Band changes stay possible after the reference columns are known.** A3.8 allows an amendment any time "before our rule is scored". It is disclosed and separately gated, so this is a limit, not a defect.

**What holds.**
- A3.3's convergence rule is numeric and stricter than A1.1. The starting n and stretching are not given; the doubling rule largely contains that.
- `rows.json` is unchanged since ca4a844: 108 rows, 82 distinct cases. `verify_logs.py` reproduces `validation/turbmom_b1d_rows.py` (OK).
- Dropping the 3-D mismatch rule flips nothing in the committed runs. Its two failures (k-ω, annulus α 0.0244) also miss their bands.
- The ban on the name "1-D complete" in A3.5 is honest.

## MUST FIX BEFORE FREEZE
1. The known-results paragraph: all 59 F1/F2 rows, the Dedalus values, the uncommitted F6 values, and the fail-to-pass effect on k-ω rows.
2. The frame convention for every F3 rotating row and each model.
3. The F8 claim, and its free-stream values for k-ω and SST.
4. The ΔU⁺ extraction definition.
5. The F6 gas, forcing and model-form settings.
6. A rule for multiple steady solutions.
7. The status of each clause in finding 7, including whether the setup gates still apply.
8. A3.4: "settled", the result of a disagreement, and per-model coverage.
9. A3.6: whether the rule can be checked off without F7 and F5-transitional, and which frozen rule is meant.

WHAT THE RESULT MAY CLAIM: nothing yet under section 20. Once fixed, converged 1-D scores on "wall-bounded 1-D" rows with chosen bands.

WHAT IT MAY NOT CLAIM:
- blindness;
- completeness of 1-D momentum transport;
- any 2-D or 3-D consistency;
- comparability with SU2-scored or v7 headlines;
- that the bands are measurement uncertainty (92 of 108 primaries were not read).

NOT CHECKED:
- The Dedalus and SU2 runs were read, not re-run.
- `scores_f1f2f6.md` on the branch is stale (it lists most rows as "no run result"), so I used the per-run JSON files.
- SU2 convergence quality beyond the recorded grid differences.
- The sealed vault.
- Primary papers.
- Whether findings 3 and 5 actually flip a row.

FINAL: **NOT FROZEN**. Must-fix items 1-9 above.
