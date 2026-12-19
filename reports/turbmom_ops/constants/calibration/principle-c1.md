# Calibration rows: principle-c1 and the two reference models (benchmark v7)

**Machine-readable declarations.** [`principle-c1.json`](principle-c1.json), [`komega2006.json`](komega2006.json) and
[`sa.json`](sa.json). `tools/progress.py` reads them through `progress_benchmark.json` (v7, key `calibration`).

**History.**
1. The first version (72354284) was audited by the [judge](../../judge/principle-c1_calibration_audit.md) and the
   [referee](../../referee/principle-c1_calibration.md).
2. v7 (42dd123) was [not upheld](../../judge/benchmark_v7_audit.md): the columns were sorted at different levels.
3. This revision applies one data-set-level standard to all three columns.

**Location.** The files are in `constants/calibration/` because `tools/constants.py` reads every `constants/*.json`
as a rule registry.

## The standard (the same for every column)

A row is a calibration row of a column in any of these cases:
- **(a)** A constant of the column was fitted on that row's data set.
- **(b)** The choice that governs the row was first fixed in a commit, or in the model's defining publication, that
  showed the outcome of that row or of its data set. This is the referee's standard ("the governing choice first fixed
  in a commit showing the row's outcome"), extended here to publications.
- **(c)** The row cannot be excluded: the calibration's data are not known from any source read, and the row's data
  set was published before that source. Such a row is labelled **unverified** and counts as calibration.

A row is never-seen only when the record read excludes it, or when its data set was published after the column's
calibration source. Flow class alone never makes a row calibration. The wording is this declaration's own; only
clause (b) is the referee's. Publication dates of the data sets are listed in each reference's JSON.

## principle-c1: 68 calibration rows, 8 never-seen (commit record complete; clauses a and b)

**Where each constant was set.**

| Constant | Result | Fitted on | Commit |
|---|---|---|---|
| κ, A, p | R16 | channel Re_τ 550-4179 | `8ba34779` |
| s = ½ | R16 | picked from a printed grid of s = 0, ½, 1 | `8ba34779` |
| q | R04 | pipe 1132 | `2a1edece` |
| c | R15 | ZPG Re_θ 2001 | `cfd6dbea` |

**Rows that are calibration through choices made with outcomes in view (clause b):**
- APG rows (A1, A3);
- open channel and Couette (A2);
- all 11 free-shear rows (A5: the edge reading of R18, the branch chosen in R50).

**Never-seen rows.** The three KKH fixed-wall rows (A6). Their data arrived after every fit, and the wall-split rule
that governs them is older. The KKH moving-wall rows were dropped at v3 (2026-12-11), after the Principle's misses
there (+11%, +55%) were known; the committed reason is conditioning (`validation/turbmom_kkh_conditioning.log`). The
five separated rows are also never-seen; the Principle has no solver for them, so they count as failed.

**Scope.** All of the never-seen evidence is one data set, one family (wall), at Re_τ about 150. There is none for
boundary layers or free shear.

**"Fitted once" is not met.** The main reason: **the fitting scripts were committed with or after their runs**, so the
calibration flows, script and objective were not committed before the fit. In addition, κ, A and p were fitted three
times (46e2d60, 2a1edec, 8ba34779), and s was picked from a printed grid. q and c were fitted with earlier companion
values and never refitted; this is disclosed but is not itself a breach. The set is kept and disclosed as predating
the rule, and is tested forward with no refit.

## k-ω 2006: 21 calibration rows, 55 never-seen

Sources: Wilcox (2008), read. The 2006 book was not read.

**Calibration rows.**
- **Clause (b), data set named:**
  - plane wake rows, through σ* and σ_do (far-wake data of Fage & Falkner and of Weygandt & Mehta; our wake band includes
    Weygandt & Mehta);
  - the backward-facing step, through C_lim = 7/8 (selected with the Driver-Seegmiller reattachment printed).
- **Clause (c), unverified:**
  - mixing layer, plane jet and round jet: data not named; Wilcox's plane-jet range is identical to our band;
  - wall jet;
  - channel 180/550/950/2000 and KKH: data that predate the 2006 book;
  - NACA 4412 and NASA hump.

**Never-seen rows.** Channel 4179 (2014), pipe, open channel, plane Couette, ZPG, APG, periodic hill and cylinder.

## S-A: 16 calibration rows, 60 never-seen

Sources:
- Spalart & Allmaras (1992/1994): **not read**. No lawful copy was found; it is on the wanted list.
- Bin et al. (2023), section II: a secondary source. It says the model was calibrated on free shear, then the log
  layer, then the sublayer, and names no data set.

**Calibration rows** (all clause (c), unverified): the 11 free-shear rows, KKH, the backward-facing step and the
NACA 4412.

**Never-seen rows.** Every channel, pipe, open-channel, Couette, ZPG and APG row, the periodic hill, the NASA hump and
the cylinder. Their data sets were published after 1994.

## The split (R116 reading, no re-run)

Passed / rows. The upper end, where it differs, comes after the comma.

| Column | Calibration rows | Never-seen rows |
|---|---|---|
| Principle | 40 / 68, up to 44 | **3 / 8** (wall 3/3, separated 0/5) |
| k-ω 2006 | 13 / 21 | **18 / 55** (wall 12/19, BL 6/34, separated 0/2) |
| S-A | 4 / 16 | **26 / 60** (wall 10/23, BL 16/34, separated 0/3) |

**Each column's never-seen rows are a different set.** The counts describe each column's own record. They are not a
ranking, and the README says so.

**Effect on the Principle.** Under one standard, the references have never-seen passes on wall and boundary-layer data
sets that postdate their calibration. The Principle has those same rows as calibration rows.

## How the per-row marks are checked (`tools/progress.py`, `chain_marks`)

The marks are rebuilt from the committed chain:
- the scorecard_k.log marks;
- R109 `changed_cells`;
- R113 `moved`;
- R115 `cells`;
- R116 `cells` (lower and upper ends).

The tool refuses to run in any of these cases:
- **(1)** A base mark differs from the committed mark that R106 recorded for that cell (`turbmom_r106_verdict.json`,
  69 cells for the Principle and k-ω, 66 for S-A).
- **(2)** A row in R116's per-row `counts` lists does not carry its status.
- **(3)** A family's lower or upper total differs from R116.

The tests include the judge's swap of `kkh:CP1` and `couette509`, which is now refused, and a swap of two statuses in
the counts lists. The only rows that no per-row record covers are the wall jet, and S-A's KKH rows; the family totals
hold them.

## Owed by the coordinator (drafts, not applied here)

**`progress_history.md` row** (that file says the parent adds its rows):

> | 2026-12-19 | v7 | 39% | Principle | 39% (up to 42%) | not re-read | Calibration rows declared per column at one data-set-level standard (constants/calibration/). Headline and rows unchanged; never-seen rows printed beside it, each column's own set, not a ranking: Principle 3/8 (KKH fixed-wall only), k-ω 18/55, S-A 26/60 (references partly unverified: S-A primary and Wilcox's book not read) |

**`goal.md`.** The note and the correction of goal.md:76 are drafted in [goal_note_draft.md](goal_note_draft.md).

**Other documents that quote the bar.** `RESTART.md`, `lines.json` and the scoreboard still say v6.
