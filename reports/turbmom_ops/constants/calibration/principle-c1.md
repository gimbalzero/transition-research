# Calibration rows: principle-c1 and the two reference models (benchmark v7, 2026-12-18)

**Machine-readable declarations.** [`principle-c1.json`](principle-c1.json), [`komega2006.json`](komega2006.json) and
[`sa.json`](sa.json). `tools/progress.py` reads them through `progress_benchmark.json` (v7, key `calibration`).

**History.** The first version (72354284) was audited by the judge
([report](../../judge/principle-c1_calibration_audit.md), upheld with limits) and by the referee
([report](../../referee/principle-c1_calibration.md), concur with additions). This revision applies the owner decisions
relayed by the coordinator.

**Location.** The files are in `constants/calibration/` because `tools/constants.py` reads every `constants/*.json`
as a rule registry.

## The rule (referee's wording)

A row is a calibration row of a column if either of these holds:
- a constant of the column was fitted on that row's data, or on a flow of the same data set;
- the choice that governs the row was first fixed in a commit (or, for a published model, a publication) that showed
  the outcome of that row, of its data set or, for a published model, of its flow class.

An ambiguous case counts as calibration.

The class level for published models is an addition: their authors did not use this benchmark's data sets.

## principle-c1: 68 calibration rows, 8 never-seen

**Where each constant was set.**

| Constant | Result | Fitted on | Commit |
|---|---|---|---|
| κ, A, p | R16 | channel Re_τ 550-4179 | `8ba34779` |
| s = ½ | R16 | picked from a printed grid of s = 0, ½, 1 | `8ba34779` |
| q | R04 | pipe Re_τ 1132 | `2a1edece` |
| c | R15 | ZPG Re_θ 2001 | `cfd6dbea` |

**Ambiguous cases, all counted as calibration.**
- **A1:** the APG rows, through s.
- **A2:** open channel and Couette, through the s scan. The judge and the referee upheld this; the "without A2" split
  is not to be used.
- **A3:** the APG rows again, through the origin of the cap.
- **A5, revised:** all 11 free-shear rows. The edge-to-edge reading of R18 was committed with the free-shear outcomes
  in view. R50 chose the upper self-similar branch through xe0 = 3.0, and that choice decides `S:plane_wake`.
- **A4, "fitted once":** not met by construction. κ, A and p were fitted three times. The scripts were committed with
  or after their runs.

**KKH (A6).** The three fixed-wall rows only. The KKH data arrived after every fit, and the wall-split rule that governs
them is older. Under the referee's wording no KKH row is calibration. The three moving-wall rows were dropped at v3
(2026-12-11), after the Principle's misses there (+11%, +55%) were known. The committed reason was conditioning
(`validation/turbmom_kkh_conditioning.log`).

**Scope.** All the never-seen evidence is the three KKH fixed-wall rows. They come from one data set, one family
(wall), at Re_τ about 150. There is no never-seen evidence for boundary layers, free shear or separated flows.

## k-ω 2006: 70 calibration rows, 6 never-seen

Source: Wilcox (2008), AIAA J. 46, 2823 (owner's copy, read for this declaration).

**Calibration rows.**
- **Free shear:** σ* = 3/5 and σ_do = 1/8 were chosen from the spreading rates of the far wake, the mixing layer and
  the plane jet (Figs 1-2, Table 1). f_β was set for the round jet.
- **Backward-facing step:** C_lim = 7/8 was selected with the Driver-Seegmiller reattachment length printed (6.33H at
  C_lim = 1, 7.07H at 7/8). That is the data set of our row. It is the only data-set-level match.
- **Wall and boundary layers (ambiguous, counted):** these are counted at class level. The log and defect-layer
  coefficients come from the book, which was not read. The paper shows ZPG layers (Klebanoff and others) and APG
  layers (Samuel-Joubert, Stratford).

**Never-seen rows.** The two wall-jet rows and four separated rows.

## S-A: 69 calibration rows, 7 never-seen

Sources: Bin et al. (2023), arXiv:2310.09368, section II, a secondary summary. The primary papers (1992, 1994) were
not read; they are on the wanted list.

**Calibration rows.**
- **Free shear:** c_b1, c_b2 and σ were set on plane wakes and mixing layers. The jets are counted because the 1992
  paper reports them (a secondary report only).
- **Wall and boundary layers (ambiguous, counted):** these are counted at class level: the log layer, the sublayer,
  and f_w on the flat plate (from memory).

**Never-seen rows.** The two wall-jet rows and the five separated rows. This is provisional: re-check it once the
primary paper is read.

## The split (R116 reading, no re-run)

Passed / rows. Where an upper end differs, it is given after the comma.

| Column | Calibration rows | Never-seen rows |
|---|---|---|
| Principle | 40 / 68, up to 44 | **3 / 8** (KKH 3/3, separated 0/5) |
| k-ω 2006 | 31 / 70 | **0 / 6** (wall jet 0/2, separated 0/4) |
| S-A | 30 / 69 | **0 / 7** (wall jet 0/2, separated 0/5) |

**How the per-row marks are built.** `tools/progress.py` (`chain_marks`) rebuilds them from the committed chain:
- the scorecard_k.log marks;
- R109 `changed_cells`;
- R113 `moved`;
- R115 `cells`;
- R116 `cells` (lower and upper ends).

The rebuild refuses to run unless it reproduces R116's per-family lower and upper ends for each column. The
references' never-seen rows are rows that no column passes. So on never-seen rows only the Principle has passes, and
those come from one data set.

## Owed by the coordinator (drafts, not applied here)

**`progress_history.md` row.** That file says the parent adds its rows:

> | 2026-12-18 | v7 | 39% | Principle | 39% (up to 42%) | not re-read | Calibration rows declared per column (constants/calibration/; judge AUDIT upheld with limits, referee concur with additions). Headline and rows unchanged; never-seen rows printed beside it: Principle 3/8 (KKH fixed-wall only; free shear is calibration), k-ω 0/6, S-A 0/7; calibration rows 40/68 (up to 44), 31/70, 30/69 |

**`goal.md` note.** It is drafted in [goal_note_draft.md](goal_note_draft.md).

**Other documents that quote the bar.** Per the architecture-change checklist, `RESTART.md`, `lines.json` and
`scoreboard.md`, and the README status text outside the generated block, should name v7 and the never-seen line. The
generated block and `planner.md` were regenerated in this commit.
