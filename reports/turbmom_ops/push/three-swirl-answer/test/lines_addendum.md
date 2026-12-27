# Addendum to lines.md (lines.md itself unchanged; its hash stands)
Reason: the coordinator passed on, from the judge of the derivation, that the author's follower can stop early (one trio: gave up near c = 4.1, smaller steps go on to at least 4.98 at 65 and 4.38 at 129 frequencies).
**One rule for every case and every form** (full vertex, pairs, same-trio-only; A and B): each solve that ends as "no answer" because the wanted coupling wasn't reached or the residual stayed above 2e-4 is repeated once with
start c/8, step factor 1.05, halved in the logarithm on failure down to 1.0005, up to 80 rounds a step, 10 stored rounds; then the ranges as before. The wider ranges, if they fail from the narrower one, are followed up the same way at that range.
The first result is kept; both counts are printed, with the number of cases changed. The lines are read on the repeated result. "Range moves more than 3%" and "balance" aren't follower failures and aren't repeated.
The stored rungs come from an arc-length follower and stay as they are.
When written: 8 solves of the 40 nets (nets 2, 4, 6, 8) had been looked at, all with an answer; the number of misses among the solves finished since is given by the count printed beside this hash.
