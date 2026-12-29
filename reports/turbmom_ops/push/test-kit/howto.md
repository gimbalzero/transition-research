# How to use the kit (Alruna, 29 December 2026)
**Run.** `bash run.sh.txt exact` (or `pairs`, `rival7`, `rival10`, `formQ`, `formB`, `formC`, `hand`, or the path of a new plug); `--only 4` runs one check by itself; `--offset N` draws a second set of nets (the judge picks N). Every run adds a line to `attempts.log.txt`: time, form, hash of the plug, seed offset, first failure, what couldn't be told. The hash covers the plug file only, not the program it calls; commit both.

**Plug in a form.** Copy `forms/f_rival10.py.txt`. Give `NAME` and `form(net, ask) -> Answer` (`door.py.txt` has the fields): real modes, `net.L`, `net.A`, `net.Q`, start `net.R0`; `ask.kind` 'settled' or 'march', `ask.res` 1 or 2. Return `R`, and the energy each trio hands each leg (`flux_of_T`). A form written as "trios at given R" can use `door.settle_given_R`. A nets-only form answers `cannot` where it isn't defined; that is never a pass. For check 6 add `form_flow(cell, V, res)`. If the form has trios and foursomes, return them when `ask.table` is set (`Answer.X4`, `X4t`): check 2 then judges the whole table of averages; else it prints `not supplied`.

**Plug in its best solver.** "No answer" only warns until someone else's solver agrees. Rival 10 first "failed" check 3 only because I had plugged in its simple repetition, which its own page had replaced. Before believing a `none`, show it isn't the solver.

**The words.**
- **fail:** a line that may stop was crossed at both resolutions. It says this equation, as programmed, breaks that demand on small made-up nets. It doesn't say why, or what would help, and not that the idea is dead.
- **warn:** a line that may not stop was crossed, or there was no answer: the table, `none`, 3a, 4b, 6. The kit goes on. Each check's heading says which of its parts may stop.
- **can't tell:** between the lines, the resolutions disagree, or the form isn't defined on those nets. Not a pass. It stays on the record.
- **pass:** no line was crossed; list every "can't tell" and warn beside it. Not right, not close, not better than another: a form the judge spoilt on purpose got through checks 1 to 5 unfailed. No check asks for closeness at strong exchange. Judges and the sealed exam stay.

**A fail counts once somebody other than the form's author has rerun it** (rule 6), 1b also at smaller exchange (`--smaller`): 1b reads a little more than the first correction. A fail at 1b means "misses the neighbours' push", not "useless in a flow". 3b and 3c don't count against a form that rests on energy balance. The guess and pairs beside a miss are for scale, never to rank forms by (rule 6). Check 6 only warns and runs only with `--only 6`; the exact answer passes it (unjudged).

The kit chooses nothing. A form changed to get through it is a new attempt (one attempt and at most one forced repair), and its numbers are not to be tuned on the kit's output. A judge rules on the kit before its word counts.
