# I27 first kill screen and the thin-bubble measure check (sketch lane)

**Every number here is SCREEN-GRADE.** None of these numbers is evidence. None goes on the scoreboard, into the
README or into a result. This is a data-only screen on committed mean profiles: no solver was run on the rule and no
held-out data were used. Owner approval 2026-12-20, branch `claude/i27-screen`, cut from main at f786142.

Freeze history (each item pushed before the computation it governs):
- d2578f5: P1–P5 and the kill condition, copied verbatim from the charter.
- 11b1d07: solver validated, then the method addendum and the Task B rule frozen.
- b6260cc: Task B run.
- ab5b316: Addendum 2 (numerical fixes), committed before the full Task A run.

## Verdicts

| Item | Verdict | Basis |
|---|---|---|
| Solver validation (tanh, Huerre & Monkewitz 1985) | **PASS** | R_t = 1.313–1.318 against 1.315 (≤ 0.24%), for Re 1000/4000, N 80/120, lid ±12/±16 |
| P1 attached controls | **FAIL** (frozen reading) | Bobke m18n and the plane jet are UNDETERMINED, which counts as ON; the other 6 controls are stable |
| P2 sharp lips, 0–0.3 L_b | **PASS** | D&S α0 and α6: every station has a verified convective saddle or is temporally stable (SPLINE-flagged) |
| P3 thin flows | **FAIL** (frozen reading) | Coleman C (1 station) and the bump (2 stations) are UNDETERMINED, so counted ON; every verified saddle is convective |
| P4 smooth flows | **PASS** (frozen reading) | 27/27 are "ON", **but only through UNDETERMINED stations**: no smooth station has a verified ω₀ᵢ > 0. Curved step ON, D&S α6 OFF, so the pair splits |
| P5 ordering | **FAIL** | No station anywhere has a verified ω₀ᵢ > 0, so I = 0 for all 33 flows and Spearman is undefined. Not ≥ +0.5 (or ≥ +0.4 in Xiao), and not ≥ +0.3 |
| **Kill condition** | **KILLED** | Three clauses fire: P1 fails (the plane jet has no wall, so the y⁺ 30 qualifier cannot exempt it); a thin flow is misclassified (Coleman C, bump); P5 is below +0.3 |

**Sensitivity reading** (counting UNDETERMINED as OFF; not frozen, reported because Addendum 2 promised it): P1, P2 and
P3 PASS, and P4 FAILS. On that reading 0/27 smooth flows are ON, the curved step is OFF so the pair does not split, and
P5 still fails. **The verdict is still KILLED**, through different clauses. No consistent treatment of the
UNDETERMINED stations lets I27 survive.

**What the screen shows (the substance).** 364 of the 651 stations give a saddle confirmed on two grids, and **every
one is convective**. The largest verified ω₀ᵢ⁺ by class (post hoc, `posthoc_groups.log`):

| Class | Largest verified ω₀ᵢ⁺ |
|---|---|
| Sharp | −0.044 |
| Xiao | −0.058 |
| Smooth | −0.099 |
| Control (wall jet) | −0.155 |
| Thin | −0.187 |

With the measured eddy viscosity, no measured profile is shown to be absolutely unstable, so the gate max(ω₀ᵢ, 0) would
be identically zero on every verified station. The ordering is also the wrong way round: the sharp lips come closest to
the absolute threshold, not the smooth bubbles. That is I22's failure pattern in a new form.

The remaining 245 stations (214 of them Xiao, 24 smooth, 2 sharp, 3 thin, 2 controls) are temporally unstable
(median temporal ω_i⁺ 0.00–0.08), but the Newton saddle search did not converge to a saddle that reappears on the 1.5N
grid. This is a limitation of my search (see Limits), not a finding in I27's favour. It sits in thin flows and in
controls as well as in smooth flows, so it cannot produce the on/off split the charter needs.

## Task B: thin-bubble growth measure (anomaly 1)

Rule frozen before computing (PREDICTIONS.md, Task B). Window 0.1–0.75 L_b. Full output in `task_b.log`.

| Flow | n | ratio_l | ratio_ω | ratio_θ | D = max/min | In band 0.9–1.6? | C_δω = 2β_ω (WMM 0.16) |
|---|---|---|---|---|---|---|---|
| Coleman A | 17 | 0.56 | 0.46 | 0.38 | 1.48 | no | 0.054 |
| Coleman B | 19 | 0.52 | 0.33 | 0.39 | 1.59 | no | 0.039 |
| Coleman C | 24 | 0.29 | 0.78 | 0.41 | 2.72 | no | 0.092 |
| Gaussian bump | 41 | 0.79 | 0.85 | 0.71 | 1.19 | no | 0.100 |
| conv-div | 29 | 0.95 | 0.54 | 0.70 | 1.74 | yes (ratio_l) | 0.064 |

**Verdict under the frozen rule: ARTEFACT.** D > 1.5 on 3 of 5 flows (Coleman B, Coleman C, conv-div), and conv-div's
ratio_l of 0.95 falls inside the canonical band. ratio_l and ratio_ω reproduce the inventor's screens.log exactly.

Facts the rule does not weigh, stated without changing the verdict:
- The momentum-thickness measure puts all five flows in a narrow slow range, 0.38–0.71.
- None of the five reaches the Wu, Meneveau & Mittal 2020 rate: C_δω is 0.04–0.10 against 0.16, which is ratio_ω 0.33–0.85 against 1.35.
- The window 0–0.5 L_b moves ratio_ω for Coleman A and C to 2.05 and 2.16 (a sensitivity, `task_b.log`).

So the measures disagree on the size and ranking of the slowness, which is what the rule tests. Whether all three
measures agree that thin bubbles are slower than canonical is a separate question that this rule did not ask.

## Deviations (all disclosed in PREDICTIONS.md before the run they affect)

1. **ν_t is the measured eddy viscosity −uv/U′ (regularised), not the base closure's ν_t.** The charter asks for the
   base closure's ν_t, but on a separated station the Principle's ν_t needs a field solve. This choice affects every
   verdict, because ν_t damps the KH mode (Re_t = ΔU·δ_ω/ν_t,max ≈ 100 on the hump).
2. **The smoother was replaced** (the GCV spline collapsed to a straight line). Spurious modes are rejected with a
   1.5N grid and the Howard semicircle filter. UNDETERMINED counts as ON. A handful of trial stations computed with the
   faulty smoother were seen; none of those numbers is used.
3. **The task prompt's "2R ≈ 1.315"** was read as R = 1.315, the published threshold.
4. **P5's n 33** is the inventor's screen5 set (Balakumar excluded). Balakumar is reported as a side value.
5. **Wu, Meneveau & Mittal 2020's C_δω = 0.16** comes from a fetched summary of the fig. 16a caption, not a verbatim
   quote. It is used for comparison only.
6. **Commit trail.** `task_a.log` is re-printed from `task_a_results.json`: the first report call of the full run
   crashed on a missing key after the results were saved. The fix touched only the reporting.

## Limits

- **Pinch condition.** The Briggs–Bers pinch is not checked separately. Saddles are reached by continuation from the
  temporal maximum with α_i < 0 starts.
- **UNDETERMINED stations.** 245 of 651 have no verified saddle.
- **Local criterion.** A local (parallel-flow) criterion stands in for a 2-D global mode.
- **Resolution check.**
  - With UNDETERMINED read as OFF, only 2 stations change sign between N 80 and N 120.
  - With UNDETERMINED read as ON, the 75 listed in the log are mostly UNDETERMINED flipping, not verified values.
  - Every eigenvalue used was confirmed on a second grid.
- **Data quality.** D&S profiles are sparse LDV data (SPLINE-flagged). U″ from measured data is noisy near the wall.

## Files

- `PREDICTIONS.md`: frozen predictions and addenda.
- `osabs.py`: the solver.
- `validate_tanh.py` / `.log`: the validation.
- `profiles.py`: station loader, as in the inventor screens.
- `task_a.py`, `task_a.log`, `task_a_results.json`: Task A. Run with `OMP_NUM_THREADS=1 .venv/bin/python -I task_a.py`
  (about 1 h on 4 cores), or with `--from-json` to re-print the report.
- `posthoc_groups.py` / `.log`: descriptive class breakdown.
- `task_b.py` / `.log`: Task B.

## Papers

- Huerre & Monkewitz 1985 (validation target).
- Wu, Meneveau & Mittal 2020, JFM 883 A45 (C_δω).
- Reynolds & Hussain 1972 (operator form).
- Kosloff & Tal-Ezer 1993 (grid map).
- Howard 1961 (semicircle theorem).
- The data sources of every flow, through their data READMEs: Driver & Seegmiller 1985; Greenblatt et al. 2006;
  Bentaleb et al. 2012; Krank et al. 2018; Uzun & Malik (hump 2017, bump 2025); Coleman, Rumsey & Spalart 2018;
  Xiao et al. 2020; Balakumar et al. 2015; Laval & Marquillie (conv-div); Hoyas & Jiménez; Pirozzoli et al. (Couette);
  Schlatter & Örlü 2010; Bobke et al. 2017; Mehta 1991; van Reeuwijk & Holzner 2014; Eriksson, Karlsson & Persson 1998.

All are in `reports/turbmom_ops/papers.md`. The two new rows are added there, and both PDFs are wanted (no open copy is
known).
