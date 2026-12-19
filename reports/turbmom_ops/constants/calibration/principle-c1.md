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
- **(b)** The choice that governs the row was first fixed in a commit that showed that row's outcome. This clause is
  the referee's, verbatim: "the choice that governs the row was first fixed in a commit that showed that row's outcome"
  (referee/principle-c1_calibration.md:22). Two extensions are ours: the outcome of the row's data set counts as well,
  and so does a model's defining publication in place of a commit.
- **(c)** *Our clause.* The row cannot be excluded: the calibration's data are not known from any source read, and the
  row's data set was published before that source.
- **Same-year or mixed-date** (*our clause, UNJUDGED*). If a row's data set dates from the calibration source's year, or its band
  rests on several data sets of which at least one predates the source, the row is ambiguous and counts as calibration.

Every row counted under (c) or the same-year/mixed-date clause is labelled **unverified**. A row is never-seen only
when the record read excludes it, or when every data set behind it is from a later year than the column's
calibration source. Flow class alone never makes a row calibration.

**The same-year/mixed-date clause is unjudged.** It was written after the judge's re-audit had seen the counts, and
no judge has read it (referee/benchmark_v7.md). It only lowers the references' never-seen counts. Without it:
- k-ω would read up to 21/59 (channel 550, 934 and 2000 and the NASA hump);
- S-A would read 27/63 (wake rows only), 27/65 (with the round-jet rows) or up to 27/67 (with the wall jet).

**Lower bounds, narrowly.** The references' never-seen counts are lower bounds only with respect to their constants
and the unread sources: unverified rows may move to never-seen once those sources are read. The bound does not cover
benchmark conventions. Result 116's F8 convention was chosen with every column's APG outcomes known (see the
`progress_benchmark.json` note). Under a reading that counts it, the references' APG rows would not be never-seen.
The Principle's 3/8 is unaffected.

Publication dates are listed in each reference's JSON (`dates`). The channel dates follow
`data/channel_dns/README.md`: Hoyas & Jiménez 2006 data and 2008 statistics; the Re 180 header also cites del Álamo &
Jiménez 2003; Lozano-Durán & Jiménez 2014 for Re 4179.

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
  - channel 180 (data from 2003, per its header) and KKH: data that predate the 2006 book;
  - channel 550, 934 and 2000 (Hoyas & Jiménez 2006 data): the book's year, so counted under the unjudged clause.
    k-ω passes all three;
  - NACA 4412 (1979), and the NASA hump (2004 data, 2006 paper: mixed-date).

**Never-seen rows.** Channel 4179 (2014), pipe, open channel, plane Couette, ZPG, APG, periodic hill and cylinder.

## S-A: 16 calibration rows, 60 never-seen

Sources:
- Spalart & Allmaras (1992/1994): **not read**. No lawful copy was found; it is on the wanted list.
- Bin et al. (2023), section II: a secondary source. It says the model was calibrated on free shear, then the log
  layer, then the sublayer, and names no data set.

**Calibration rows** (all unverified):
- **Clause (c):** the plane jet and the mixing layers (bands from experiments before 1992), KKH, the backward-facing
  step and the NACA 4412.
- **Mixed-date clause:**
  - the plane wake (the band ends are Moser, Rogers & Ewing 1996/1998; the experiments inside it are from 1986-1993);
  - the round jet (1969 to Hussein, Capp & George 1994, the paper's year);
  - the wall jet (1983; 1998);
  - the two ratios.

Dates corrected after judge/benchmark_v7_audit_rev1.md finding 1. If only the DNS ends of the wake band counted, S-A
would read 27/63; if the round jet moved as well, 27/65.

**Never-seen rows.** Every channel, pipe, open-channel, Couette, ZPG and APG row, the periodic hill, the NASA hump and
the cylinder. Their data sets were published after 1994.

## The split (R116 reading, no re-run)

Passed / rows. The upper end, where it differs, comes after the comma.

| Column | Calibration rows | Never-seen rows |
|---|---|---|
| Principle | 40 / 68, up to 44 | **3 / 8** (wall 3/3, separated 0/5) |
| k-ω 2006 | 13 / 21 | **≥ 18 / 55** (wall 12/19, BL 6/34, separated 0/2; lower bound, partly unverified) |
| S-A | 4 / 16 | **≥ 26 / 60** (wall 10/23, BL 16/34, separated 0/3; lower bound, partly unverified) |

**Scope of the Principle's 3/8.** All three passes are one data set (KKH fixed-wall), in the wall family, at Re_τ
about 150. The other 5 of the 8 rows are separated flows with no Principle solver. The README states this next to the
number.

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

> | 2026-12-19 | v7 | 39% | Principle | 39% (up to 42%) | not re-read | Calibration rows declared per column at one data-set-level standard (constants/calibration/). Headline and rows unchanged; never-seen rows printed beside it, each column's own set, not a ranking: Principle 3/8 (KKH fixed-wall only), k-ω at least 18/55, S-A at least 26/60 (lower bounds, partly unverified: S-A primary and Wilcox's book not read) |

**`goal.md`.** The note and the correction of goal.md:76 are drafted in [goal_note_draft.md](goal_note_draft.md).

**Other documents that quote the bar.** `RESTART.md`, `lines.json` and the scoreboard still say v6.
