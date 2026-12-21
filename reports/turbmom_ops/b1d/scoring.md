# B1D scoring script: answers format and the readings taken

Script: [`tools/b1d_score.py`](../../../tools/b1d_score.py). Rules: [`SPEC.md`](SPEC.md) sections 3 to 9 and 13. It was
written before any answer for a benchmark row was given to it; it has been run on made-up answers only
(`tests/test_b1d_score.py`, `validation/turbmom_b1d_score.py` with its `.log`). **Not judged yet.**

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
                   "wilcox_rough_condition": false}   // optional: labels rows with k_s+ > 400 as extrapolation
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
 "iteration_converged": true,              // false: the other numbers may be left out
 "grids": [200, 400],                      // n and 2n, the last two
 "values": [15.70, 15.71],                 // the row's quantity on those grids (Delta U+ rows: U+ of this solve)
 "value_tight": 15.71,                     // on the finest grid at the tighter tolerance
 "tol": 1e-7, "tol_tight": 1e-8,
 "nut_max": 50.0,                          // largest nu_t/nu; free shear: largest nu_t/(U_s L)
 // free shear and sink flow only:
 "ambient_sequence": [...],                // the quantity at each ambient level (free) or reduction (sink); for the
                                           // sink each entry is {"Re_theta": .., "H": ..}; null only for a sink model
                                           // whose ambient value is fixed (S-A)
 "domain_sequence": [...],                 // the first domain and each doubling, same entry form
 // only when the rule has no defined form for the flow:
 "cannot_run": "no defined form"}
```

**Statuses.** The script works out every start's and every row's status from the numbers. The status words in the
answers are only compared with its own; a difference stops the run. So the producer's words are about **this row's
quantity**, not about the case as a whole (unclear point 3).

**Refused:** unknown row id or column; two answers for one row and column; a repeated JSON key; NaN or infinity
anywhere; inputs that differ from the frozen ones; unknown or missing keys; a single-code mark on the channel, pipe or
Couette; `single_code` or `second_code` that differ within a flow and column; a side value on a row SPEC gives no such
column; a profile error for a window the row marks as skipped; an ambient sequence that stops early or goes on after it
settled.

## 2. Side values (printed, never scored)

`"side": {"inertial_frame": x, "rotation_curvature": x, "wilcox_transpiration": x,
"ambient_sensitivity": {"name": x}, "profile": [{"wall": "wall", "window": "outer", "rms": x}]}`

`inertial_frame`: rotating channel and pipe. `rotation_curvature`: F3. `wilcox_transpiration`: F4. The profile errors of
design section 4.2 are printed as supplied; the script does not compute them or their band. Where none is given the table
says "none given".

## 3. What is printed

Headline with and without F7 (each names its families and counts its rows passed); family and flow scores with rows
passed; rows passed at w/2, w and 2w; fitted rows counted apart; per column, every scored row (status, value, both
starts, signed error, marks, side values) and then the reported rows. Under every table, the notes of SPEC sections 3, 5,
9 and 13 that apply to its rows. The JSON file holds the same results, with the notes once. A table or headline is
labelled "wall-bounded 1-D" unless every F7 and transitional-roughness scored row is in it.

Not built: the "checked off" decision of SPEC section 10, and the checks of section 8 itself (laminar solutions,
manufactured solutions, second code); the script reads only the single-code mark and the second code's difference.

## 4. Where SPEC is unclear: the reading taken

The judge rules on this list. "Changes" says which rows or scores the other reading could move.

| # | Question | Reading taken | Alternative | Changes |
|---|---|---|---|---|
| 1 | Two starts agree within the limit: which value is "that value"? | start 1; a mark is printed if the two fall on different sides of w | the mean, or the one farther from the centre | a row within the step-2 limit of its band edge |
| 2 | "within min(0.1%, w/5)": 0.1% of what, for relative bands? | of the finest value (start 1's for the two-start test) | of the centre | only changes at the limit itself |
| 3 | Is step 2 and uniqueness judged per row or per case? A case with two rows (two walls; Re_theta and H) can pass one quantity and miss the other | per row, each with its own w; the sink ambient test uses both, as SPEC says | one status for the case, the worst of its quantities | sibling rows of annulus, Couette-Poiseuille KKH and Corenflos, curved channel, injection, rotating channel and sink: pass or fail could become unconverged or not unique. The solver branch's `two_starts` works per case, so its adapter must work out the word per row |
| 4 | Delta U+: what meets "steps 2 to 4"? | the smooth solve and the rough solve each, on their own U+ with the row's absolute limit, **and** the difference; the two fully rough rows are treated the same way, although the sentence is written for the transitional ones | the difference only (what the solver branch does); or a relative limit on each solve | the 8 Delta U+ rows: this is the strictest reading and can turn a verdict into unconverged. The limit on a Barros solve is 0.00096 U+ |
| 5 | One start cannot run, the other is unconverged | unconverged ("whatever the other start gives") | cannot run (the free-shear solver does this) | the label only; both fail |
| 6 | Smooth and rough solves fail differently | unconverged, then cannot run, not unique, laminar | another order | the label only |
| 7 | Free shear: "double the domain ... repeat, at most three times" | up to four doublings (five values) | three doublings in all (the judge's report speaks of the third) | an F7 row that settles only on the fourth: pass or fail against unconverged |
| 8 | Sink: doubling the domain changes the result; SPEC names no status | unconverged | cannot run | the label only |
| 9 | "no score is reported for its family" | per column: that family's score and the incomplete flow's score are withheld; complete flows are printed; the headline needs every column | withhold the family's flow scores too, or the family for all columns | what is printed, not any score's value |
| 10 | "Fitted rows are marked and counted apart" | they stay in the flow, family and headline scores, with a separate tally; a label beginning "cal" is fitted ("unverified" included); "source not read", "not named in source read", "not known" are not known | take fitted rows out of the scores | every score of a column with fitted rows |
| 11 | What do rows passed count against? | all scored rows of the set, with the number run; a row without a converged verdict passes at no width | rows run only | the printed counts |
| 12 | Edges of the band | "inside w" and "inside 2w" include equality (rounding slack 1e-9) | strict | a row exactly on an edge |
| 13 | Single-code on the channel, pipe or Couette | refused, since section 8 says every model is covered there | accept and mark | whether such answers can be scored |
| 14 | "that pair is 'not run'" after a second-code disagreement | every row of the flow and column, whatever its status | only the rows the disagreement touches | that flow's and family's scores |
| 15 | Step 3 not carried out as written (tolerance not tenfold, grids not n and 2n, more than 25600 points) | unconverged | refuse the answers | the label only |
| 16 | "by less than" (free-shear ambient) against "within" (sink) | strict for free shear, inclusive for the sink | one of them for both | a change exactly at the limit |
| 17 | "printed beside every score": may a side value be missing? | yes, printed as "none given"; which columns need one depends on the model, and no rule here depends on a column | refuse | nothing scored |
| 18 | "Every table ... repeats the ones that apply" | the full text under each Markdown table | one numbered list, referred to | layout only |
| 19 | Which rows are labelled extrapolation of Wilcox's roughness condition | k_s+ > 400, in columns that declare the condition | every Nikuradse row | a label only |
| 20 | Reported rows | shown as "reported" when converged, with the signed error where there is a band; never in any count | | nothing scored |
| 21 | "notes each table must carry": does section 9's list of already-known model results belong to them? | no: the table says the rows and bands were not blind, and SPEC holds the numbers | reprint them | nothing scored |

## 5. Limits of the script

- It trusts the numbers it is given. It cannot tell that two starts were in fact two starts, that `nut_max` is the
  largest value, that the free-shear domain was set as SPEC says, or that the sequences belong to the values.
- `ambient_sequence: null` on a sink row is accepted for any column, because no rule may depend on the column's name.
- The two rows of one sink case (and of other two-row cases) are not compared with each other.
- The counts "25 centres without a second route, 13 checked indirectly" are tied to flows in the code (`second_route`);
  the row files do not store them.
- `tools/verify_logs.py` compares numbers within 0.1 absolute; the unit tests are the exact check.
