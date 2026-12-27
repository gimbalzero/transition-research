# Exact answers for the test of ring forms (Drusilla)
**`exact_answers_CLOSED.json` is closed to whoever grows or repairs a form.** sha256 starts 6f03dadb. It was finished at 08:41 UTC on 26 December, before the examiner saw any form.
The lines (`../lines.md`) were fixed at 04:58 UTC, before these nets were solved, and haven't changed.

## Notes beside the page of lines
1. **One departure, decided before any form was seen.** Section 2 of the lines takes the linear program's answer where its degrees 14 and 18 agree. The stored answer is the long random run for every net instead. Reason: of 68 answers the linear program called settled, 6 were off by more than 0.01 in ln h and 4 by more than 0.005 in d. On net 2009 at half memory it was off by 7% in h; a separate second program agrees with the random run. No line moves.
2. **What may reach further:** the settled test of the earlier six-swirl work is the same one, so single entries of its table for nets 1 to 40 may be wrong. Only nets 1 and 27 were checked there by a random run. Not checked here.
3. Not settled: net 2005 at both strengths, net 2047 at a third.
4. Some runs were redone with shorter time steps after blowing up; most runs on the larger nets were a third as long as planned, decided on precision alone.

Programs are stored as `.txt` copies. Build the random run with `gcc -Ofast -march=native -o mc mc.c -lmvec -lm`.
