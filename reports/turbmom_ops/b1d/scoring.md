# B1D scoring script: answers format and the readings taken

Script: [`tools/b1d_score.py`](../../../tools/b1d_score.py). Rules: [`SPEC.md`](SPEC.md) sections 3 to 9 and 13. It was
written before any answer for a benchmark row was given to it; it has been run on made-up answers only
(`tests/test_b1d_score.py`, `validation/turbmom_b1d_score.py` with its `.log`). **FROZEN WITH LIMITS at 4979057**
(`../judge/b1d_scorer_gate3.md`; earlier readings `b1d_scorer_gate1.md`, `b1d_scorer_gate2.md`). SHA-256 of the frozen script:
`64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d`. Any edit to it ends the freeze. SPEC section 4 now states the readings of points 1, 3, 4 and 22 (owner's approval, 2026-12-21; SPEC section 12).

```
python tools/b1d_score.py answers.json --md tables.md --json tables.json
```

Exit status 2 means the answers were refused; nothing is written.

## 1. Answers format (`b1d-answers-1`)

```jsonc
{
  "format": "b1d-answers-1",
  "invented": false,                       // optional; true prints a banner saying the answers are made up
  "columns": {
    "<any name>": {"cal_key": "S-A",       // which stored calibration label to read: S-A, k-omega-2006, SST,
                                           // principle-c1, or null
                   "reference": null,       // which SPEC section 7 column it is: S-A, k-omega-2006, SST or null;
                                           // used only to name the absent ones, never by a scoring rule
                   "wilcox_rough_condition": false,   // optional: labels rows with k_s+ > 400 as extrapolation
                   "section8": {"<flow>": {            // SPEC section 8, checks 1 and 2, per flow of this column
                       "laminar":      {"result": "pass", "log": "<path>"},    // pass | fail | not done
                       "manufactured": {"result": "pass", "log": "<path>"}}}}  // log may be null if not done
  },
  "answers": [ {                           // one object per row and column; a missing one is "not run"
      "row_id": "...",                     // from rows.json or rows_f7_f5t.json
      "column": "<a declared name>",
      "inputs": {...},                     // the row's case_inputs without "note", unchanged
      "status": "turbulent",               // turbulent | laminar | not unique | unconverged | cannot run
      "single_code": false,
      "second_code": {"max_rel_difference": 0.0002},  // of the flow and column pair: same number on all its rows;
                                           // required unless single_code (or the row is "cannot run")
      "provenance": {"commit": "...", "script": "..."},
      "solves": {"main": {"starts": [<start 1>, <start 2>]}},
                                           // Delta U+ rows: "smooth" and "rough" instead of "main"
      "side": {...}                        // optional, section 2 below
  } ]
}
```

A start:

```jsonc
{"start": 1,                               // 1: SPEC's starting nu_t; 2: ten times that
 "status": "turbulent",                    // turbulent | laminar | unconverged | cannot run
 "iteration_converged": true,
 // when false, no other number is needed but the record of the attempt:
 //   "grid": 25600, "attempts": ["what was tried", ...]
 "grids": [200, 400],                      // n and 2n, the last two, in intervals as in the solver
 "values": [15.70, 15.71],                 // the row's quantity on those grids (Delta U+ rows: U+ of this solve)
 "value_tight": 15.71,                     // on the finest grid at the tighter tolerance
 "tol": 1e-7, "tol_tight": 1e-8,
 "nut_max": 50.0,                          // largest nu_t/nu; free shear: largest nu_t/(U_s L)
 // sink only, with "ambient_sequence": null (both k and omega null or zero):
 //   "ambient_null": {"reason": "...", "k": null, "omega": null}
 // free shear and sink flow only:
 "ambient_sequence": [...],                // the quantity at each ambient level (free) or reduction (sink); for the
                                           // sink each entry is {"Re_theta": .., "H": ..}; null only for a sink model
                                           // whose ambient value is fixed
 "domain_sequence": [...],                 // the first domain and each doubling, same entry form
 // only when the rule has no defined form for the flow:
 "cannot_run": "no defined form"}
```

**Statuses.** The script works out every start's and every row's status from the numbers. The status words in the
answers are only compared with its own; a difference stops the run. So the producer's words are about **this row's
quantity**, not about the case as a whole (unclear point 3).

**An unfinished procedure is refused**, not counted against the model: grids that are not n and 2n or are finer than
25600 or cannot reach 25600 by doubling; a last change over the limit with the finest grid below 25600 (for Delta U+, the difference too); a second
tolerance that is not tenfold tighter; an ambient or domain sequence that stops before it settles and before its last
level or allowed repeat, or goes on after it settled. "Unconverged" therefore records a finished attempt: step 2 unmet at
25600, step 3 unmet, the domain still moving after every repeat, or an iteration that failed (with its grid and
attempts).

**Solver checks (SPEC section 8, "before a row is scored").** All rows of a flow and column are "not run", whatever their
status, unless checks 1 and 2 both passed, and unless their two codes agree where there are two. All rows of a flow are
"not run" if no column that passed those checks has an agreeing second code on it. The one exception: a row declared
"no defined form" (by both starts of a solve) stays "cannot run" and counts as a fail. A "not run" row prints why (no
answer given, check not passed, codes disagree) and, if it was answered, the status worked out, marked "not scored".
The checks and their log paths are printed in their own table.

**Also refused:** unknown row id or column; two answers for one row and column; a repeated JSON key; NaN or infinity
anywhere; inputs that differ from the frozen ones; unknown or missing keys; a single-code mark on the channel, pipe or
Couette; `single_code` or `second_code` that differ within a flow and column; a side value on a row SPEC gives no such
column; a profile error for a window the row marks as skipped; a null ambient sequence without its reason, or with a
non-zero ambient k or omega.

## 2. Side values (printed, never scored)

`"side": {"inertial_frame": x, "rotation_curvature": x, "wilcox_transpiration": x,
"ambient_sensitivity": {"name": x}, "profile": [{"wall": "wall", "window": "outer", "rms": x}]}`

`inertial_frame`: rotating channel and pipe. `rotation_curvature`: F3. `wilcox_transpiration`: F4. The profile errors of
design section 4.2 are printed as supplied; the script does not compute them or their band. Where none is given the table
says "none given".

## 3. What is printed

Headline with and without F7 (each names its families and counts its rows passed); family and flow scores with rows
passed; rows passed at w/2, w and 2w; fitted rows counted apart; the section 8 checks; per column, every scored row (status, value, both
starts, signed error, marks, side values) and then the reported rows. Under every table, the notes of SPEC sections 3, 5,
9 and 13 that apply to its rows. The JSON file holds the same results, with the notes once. A table or headline is
labelled "wall-bounded 1-D" unless every F7 and transitional-roughness scored row is in it. When a family is missing or
withheld, the title and the headline line say "partial" and name the families left out. Under every Markdown table stand
the SPEC section 7 reference columns that are absent and the SHA-256 of both row files, the answers file and the script (the JSON file holds them once).

Not built: the "checked off" decision of SPEC section 10. The script does not run the checks of section 8 or open their
logs; it reads the declared results and the second code's difference.

## 4. Where SPEC is unclear: the reading taken

The judge rules on this list. "Changes" says which rows or scores the other reading could move.

| # | Question | Reading taken | Alternative | Changes |
|---|---|---|---|---|
| 1 | Two starts agree within the limit: which value is "that value"? | the scored value is the finest-grid value of start 1 at the ordinary tolerance; a mark is printed if the two starts fall on different sides of w | the mean, or the one farther from the centre | a row within the step-2 limit of its band edge |
| 2 | "within min(0.1%, w/5)": 0.1% of what, for relative bands? | of the finest value (start 1's for the two-start test) | of the centre | only changes at the limit itself |
| 3 | Is step 2 and uniqueness judged per row or per case? A case with two rows (two walls; Re_theta and H) can pass one quantity and miss the other | per row, each with its own w; the sink ambient test uses both, as SPEC says | one status for the case, the worst of its quantities | sibling rows of annulus, Couette-Poiseuille KKH and Corenflos, curved channel, injection, rotating channel and sink: pass or fail could become unconverged or not unique. The solver branch's `two_starts` works per case, so its adapter must work out the word per row |
| 4 | Delta U+: what meets "steps 2 to 4"? | the smooth solve and the rough solve each, on their own U+ with the row's absolute limit, **and** the difference; the two fully rough rows are treated the same way, although the sentence is written for the transitional ones | the difference only (what the solver branch does); or a relative limit on each solve | the 8 Delta U+ rows: this is the strictest reading and can turn a verdict into unconverged. The limit on a Barros solve is 0.00096 U+ |
| 5 | One start cannot run, the other is unconverged | unconverged ("whatever the other start gives") | cannot run (the free-shear solver does this) | the label only; both fail |
| 6 | Smooth and rough solves fail differently | unconverged, then cannot run, not unique, laminar | another order | the label only |
| 7 | Free shear: "double the domain ... repeat, at most three times" | up to four doublings (five values); a shorter unsettled sequence is refused | three doublings in all (the judge's gate report on F7 speaks of the third) | an F7 row that settles only on the fourth: pass or fail against unconverged; and whether a three-doubling unsettled answer is accepted |
| 8 | Sink: doubling the domain changes the result; SPEC names no status | unconverged | cannot run | the label only |
| 9 | "no score is reported for its family" | per column: that family's score and the incomplete flow's score are withheld; complete flows are printed; the headline needs every column | withhold the family's flow scores too, or the family for all columns | what is printed, not any score's value |
| 10 | "Fitted rows are marked and counted apart" | they stay in the flow, family and headline scores, with a separate tally; a label beginning "cal" is fitted ("unverified" included); "source not read", "not named in source read", "not known" are not known | take fitted rows out of the scores | every score of a column with fitted rows |
| 11 | What do rows passed count against? | all scored rows of the set, with the number run; a row without a converged verdict passes at no width | rows run only | the printed counts |
| 12 | Edges of the band | "inside w" and "inside 2w" include equality (rounding slack 1e-9) | strict | a row exactly on an edge |
| 13 | Single-code on the channel, pipe or Couette | refused, since section 8 says every model is covered there | accept and mark | whether such answers can be scored |
| 14 | "that pair is 'not run'" (disagreeing codes, or checks 1 and 2 not passed) | every row of the flow and column, except a row with no defined form, which stays "cannot run" and fails: checks that cannot exist cannot be passed. An ambient sequence that does not settle has a solver, so it can be "not run" (judge, on 9b96cdf) | - | that flow's and family's scores |
| 15 | A step not carried out as written (tolerance not tenfold, grids not n and 2n, doubling or a sequence stopped early) | refused: it is not a result of the model (judge, on b74187f) | unconverged, a fail | rows passed and every score that holds the row |
| 16 | "by less than" (free-shear ambient) against "within" (sink) | strict for free shear, inclusive for the sink | one of them for both | a change exactly at the limit |
| 17 | "printed beside every score": may a side value be missing? | yes, printed as "none given"; which columns need one depends on the model, and no rule here depends on a column | refuse | nothing scored |
| 18 | "Every table ... repeats the ones that apply" | the full text under each Markdown table | one numbered list, referred to | layout only |
| 19 | Which rows are labelled extrapolation of Wilcox's roughness condition | k_s+ > 400, in columns that declare the condition | every Nikuradse row | a label only |
| 20 | Reported rows | shown as "reported" when converged, with the signed error where there is a band; never in any count | | nothing scored |
| 21 | "notes each table must carry": does section 9's list of already-known model results belong to them? | no: the table says the rows and bands were not blind, and SPEC holds the numbers | reprint them | nothing scored |
| 22 | "keep doubling, up to n = 25600" | 25600 intervals is the finest grid, so the last pair is 12800 and 25600; a grid that cannot reach it by doubling is refused | n = 25600 is the coarse grid of the last pair | a row that would meet step 2 only on 51200: unconverged against a verdict |
| 23 | "every other flow with at least one model" (section 8): what counts? | some column in the same answers file that passed checks 1 and 2 on the flow has a second code on it agreeing within 0.1% | a second code anywhere in the project | a file that holds one single-code column alone is "not run" on every flow it cannot cover by itself |

## 5. Limits of the script

- It trusts the numbers it is given. It cannot tell that two starts were in fact two starts, that `nut_max` is the
  largest value, that the free-shear domain was set as SPEC says, or that the sequences belong to the values.
- `ambient_sequence: null` on a sink row is accepted for any column that gives a reason and no ambient k or omega,
  because no rule may depend on the column's name; the reason is printed with the row.
- The two rows of one sink case (and of other two-row cases) are not compared with each other.
- The counts "25 centres without a second route, 13 checked indirectly" are tied to flows in the code (`second_route`);
  the row files do not store them.
- `tools/verify_logs.py` compares numbers within 0.1 absolute; the unit tests are the exact check.
