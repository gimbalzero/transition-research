# The second code's starts that are not robust (the "@f" mark of the 1-D sweeps)

Off the benchmark's rows; nothing scored rests on the second code's path. The second code (frozen) tries start factors
x1, x10, x0.1 and takes the first that settles; a sweep line says "@f" when that is not x1. Each start was run ten
times, the factor as it is and nine times multiplied by 1 + d, |d| from 1e-15 to 1e-13 (`tools/b1d_second_starts.py`;
for curved_channel also `tools/b1d_second_why.py`). Outputs in `second_code_starts/`. AVX2 is emulated on an Intel Xeon.

## How often each start settles (of 10), and which is taken

| case (sweep, SST or S-A) | class | x1 | x10 | x0.1 | first to settle | second against first code (limit 1) |
|---|---|---|---|---|---|---|
| curved_channel 0 SST | AVX-512 | 5 | 10 | 6 | x1 5, x10 5 | 0.258 |
| | AVX2 | 5 | 10 | 5 | x1 5, x10 5 | 0.258 |
| cp_cheng 11 SST | AVX-512 | 10 | 0 | 10 | x1 10 | 0.148 |
| | AVX2 | 9 | 0 | 10 | x1 9, x0.1 1 | 0.148 |
| rough_pipe 5 S-A | AVX-512 | 9 | 10 | 10 | x1 9, x10 1 | 0.151 |
| | AVX2 | 10 | 10 | 10 | x1 10 | 0.151 |
| couette 11 SST | both | 0 | 0 | 10 | x0.1 10 | 0.110 |

Every attempt that settles gives the same answer: all within 0.0021 of 0.1 % of one another (curved_channel; 0.0000 in
the other three). A failed attempt stops on the iteration cap (curved_channel also, once per class and start at most,
converged with the last refinement still changing the value). None raised an error or gave a non-finite value.

## What decides it (curved_channel 0 SST)

- The coarsest mesh (20 elements) converges, to one of several states that differ by up to 3 % in the outputs. Which one
  Newton reaches turns on the 1e-14 perturbation. On AVX-512, start x1: the attempts that reach the unperturbed state or
  the two 0.9-1.0 % from it settle; those that reach the states 0.4, 1.7 and 3.0 % away fail.
- In a failed attempt every finer mesh runs to its 600-iteration cap. The update norm wanders between about 1e-2 and 4e3
  and does not come near the 1e-9 asked for. It is not a slow approach, and nothing overflows.
- omega cannot be the cause as it was in the first code: the second code's unknown is ln(omega s^2), so omega is positive
  by construction. k goes negative at a few interior nodes during the iteration on the coarse mesh in settled and failed
  attempts alike, and is positive at the end of every mesh shown.

## Is it a machine-class matter?

No, for curved_channel, cp_cheng and rough_pipe: the same case both settles and fails from starts 1e-14 apart on one
machine, at least on one of the two classes (cp_cheng: seen only on AVX2; rough_pipe: only on AVX-512). The unperturbed
start's outcome is what a machine's rounding happens to give, so the two class logs for cp_cheng and rough_pipe record
this same fragility. couette 11 SST is not fragile: x1 and x10 fail and x0.1 settles in every attempt on both classes,
so its mark replays.

## Applied (2026-12-23, coordinator's decision)

The start is named only when it matters. `start_mark` in `validation/turbmom_b1d_sweep_common.py` returns nothing unless a
start that was run settled on another value (more than 0.1 %) than the one used; then "@used[also@other,...]". When the
first start settles the others are not run, so nothing is said about them. The second code, `tools/b1d_adapter.py` and
`verify_logs.py` are unchanged. All 21 sweep logs were remade; the only changes are the header text and four removed marks
(couette 11 and rough_pipe 5, both starts; cp_cheng's mark was only in its class log). The class logs of cp_cheng and rough_pipe are removed: emulated AVX2 replays of both pass
against the remade logs. Test: `tests/test_b1d_second_marks.py`.

Reordering the list was rejected: no one order is robust for all four (x10 never settles for couette 11 and cp_cheng 11;
x0.1 settles only about half the time for curved_channel 0), an order per case would be a per-case switch, and the list is
in the frozen `b1d_second.py`.

Not checked: unmarked solves not screened (any of them may be as fragile), and no AMD machine.
