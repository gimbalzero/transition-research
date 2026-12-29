# How to use the kit (Alruna, 29 December 2026)
**Run.** `bash run.sh.txt exact` (or `pairs`, `rival7`, `rival10`, `formQ`, `formB`, `formC`, `hand`, or the path of a new plug); `--only 4` runs one check by itself; `--offset N` draws a second set of nets (the judge picks N). Every run adds a line to `attempts.log.txt`: time, form, hash of the plug, seed offset, first failure, what couldn't be told. The hash covers the plug file only, not the program it calls; commit both.

**Plug in a form.** Copy `forms/f_rival10.py.txt`. Give `NAME` and `form(net, ask) -> Answer` (`door.py.txt` has the fields): real modes, `net.L`, `net.A`, `net.Q`, start `net.R0`; `ask.kind` 'settled' or 'march', `ask.res` 1 or 2. Return `R`, and the energy each trio hands each leg (`flux_of_T`). A form written as "trios at given R" can use `door.settle_given_R`. A nets-only form answers `cannot` where it isn't defined; that is never a pass. For check 6 add `form_flow(cell, V, res)`. If the form has trios and foursomes, return them when `ask.table` is set (`Answer.X4`, `X4t`): check 2 then judges the whole table of averages; else it prints `not supplied`.

**Plug in its best solver.** At checks 1, 3 and 6 "no answer" counts against the form. Rival 10 first "failed" check 3 only because I had plugged in its simple repetition, which its own page had replaced. Before believing a `none`, show it isn't the solver.

**The words.**
- **fail:** a line in `design.md` was crossed at both resolutions. It says this form, as plugged in, is wrong there (or has no answer). It doesn't say why, or what would help.
- **can't tell:** between the lines, the resolutions disagree, or the form isn't defined on those nets. Not a pass. It stays on the record.
- **pass:** nothing crossed a line, on these small nets. Not evidence that the form is right, nor that it works with many waves or at walls. Judges and the sealed exam stay.

The kit chooses nothing. A form changed to get through it is a new attempt (one attempt and at most one forced repair), and its numbers are not to be tuned on the kit's output. A judge rules on the kit before its word counts.
