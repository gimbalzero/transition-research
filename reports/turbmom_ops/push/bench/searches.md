# Every search for a steady state of form 1c on the channel, whatever it gave
Kept from 2026-12-26 on, by the ruling on `possible_steps.md`. Logs in `run_logs/` (until 07:40 UTC they were not in the repository, though I had said so: git ignores folders called `runs/`).
| # | Search | How | Word | What it says |
|---|---|---|---|---|
| 1 | A1, strong start | plain steps, from round 69 mixing of eight states | didn't settle (both momentum lines), 400 evaluations | nothing about the form |
| 2 | V-A1, from A1's last state | `renew_together` with the hold, and mixing | no answer on arrival, 30 evaluations | nothing; the hold makes energy |
| 3 | A2, weak start (energy 1) | as A1, mixing in the later rounds | **died** (both momentum lines), 126 evaluations | this search ended by the line for "died": largest <uv> below 1% of the wall stress, energy falling for 20 rounds. Energy was still 0.51, and the mean flow was far from rest (its own residual 0.99), so no laminar state was reached. Plan.md: a weak start may fall back without counting |
| 4 | N, strong start, no cap (the eighth form, not 1c) | as A1 | runs | |
Not a search: the real-time runs of `real_time.md` (RT1 to RT3), waiting for a judge.
Not started: P1, P2 (not frozen). Smaller trials of the search on the first user (stirred, Re_tau 20) are in `validation/`.
