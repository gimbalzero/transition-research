# Every search for a steady state of form 1c on the channel, whatever it gave
Kept from 2026-12-26 on, by the ruling on `possible_steps.md`. Logs in `run_logs/` (until 07:40 UTC they were not in the repository, though I had said so: git ignores folders called `runs/`).
| # | Search | How | Word | What it says |
|---|---|---|---|---|
| 1 | A1, strong start | plain steps, from round 69 mixing of eight states | didn't settle (both momentum lines), 400 evaluations | nothing about the form |
| 2 | V-A1, from A1's last state | `renew_together` with the hold, and mixing | no answer on arrival, 30 evaluations | nothing; the hold makes energy |
| 3 | A2, weak start (energy 1) | as A1, mixing in the later rounds | **died** (both momentum lines), 126 evaluations | this search ended by the line for "died": largest <uv> below 1% of the wall stress, energy falling for 20 rounds. Energy was still 0.51, and the mean flow was far from rest (its own residual 0.99), so no laminar state was reached. Plan.md: a weak start may fall back without counting |
| 4 | N, strong start, **no cap** (the eighth form, not 1c) | as A1, mixing in the later rounds | **didn't settle** (both momentum lines), 400 evaluations | it met the first lines at round 379 and was still closing in when its evaluations ran out; see below |
| 5 | The route by following (Fitzwilliam; page b141ded2, log `push/fast-sum/follow/A.log` at ddca85ca on `claude/push-fast-sum`; ruling `judge/push_follow_gate.md`) | settle a stirred channel, then take the stirring down; no mixing, no hold | **"no stirred state without the cap; nothing followed"**, energies 12, 24, 48 | it ended at its way in, before the cap was ever on: **no answer about form 1c**. Fitzwilliam's reading of the cause: the made-up start carries 3 to 12 times the stress the driving can hold, so the first step throws the mean flow off |
**Newton search ([direct_search.md](direct_search.md)): not run on the channel.** It missed two of the judge's checks on a made-up small case. "Stopped" means only that this program came no further, also on a road to laminar flow; nothing about form 1c follows. The trials, all on small made-up states:
| Trial | Word |
|---|---|
| Checks (i), (ii) with the ruling's 40 directions, 2% off | "stopped: linear solve", both |
| The same with 150 directions | (i) stopped, 1% off; (ii) broke off, a kept motion emptied |
| (i) from 0.2% and 0.02% off, 150 directions | "stopped: linear solve" for the nearer one, after two steps, 0.019% off, so hardly moved; the same word for the other, after four steps, 0.06% off (energy) from 0.2% |

Not a search: the real-time runs of `real_time.md` (RT1 to RT3), judged on 26 December ([audit_real_time.md](audit_real_time.md)).
Not started: P1, P2 (not frozen). Smaller trials of the search on the first user (stirred, Re_tau 20) are in `validation/`.

**Does the wrong cap of the first real-time program (present R in place of R at birth) touch these searches? No, as far as their question goes.** The search loop takes each state (U, R) as if it had always been there: memory, fading, cap and exchange are all worked out from that one R. Then R at birth is the present R by assumption, and the two caps are the same formula. What it looks for is a state that solves form 1c's steady equation, and there they agree exactly.
*But:* on the way, while R still changes from round to round, the loop follows neither cap's motion in time. That was already said of every search ("not form 1c's motion"). So A1, V-A1 and A2 keep their words, and their paths still say nothing about form 1c. N has no cap at all. The first user's bench answers (C7, C8) are steady states and stand. C9 has no cap, but its marching had the second fault, the weight of the first birth; its log is being made again.

## N beside A1 (screen-grade, one net; no word is changed by it)
| At round 400 | A1, with cap | N, no cap | First line; tenfold line |
|---|---|---|---|
| Rate of change of the averages | 2.3e-2, level since about round 240 | 1.8e-3, falling | 1e-2; 1e-3 |
| Work against loss | 5.6% | 0.21% | 0.5%; 0.05% |
| Point-by-point momentum | 4.9e-2 | 3.3e-3 | 5e-3; 5e-3 |
| Mean flow's own residual | 9.5e-2 | 4.2e-3 | -; 5e-4 |
| Lowest average over the largest | -2.0e-2, came and went | **-1.1e-2, unchanged from round 250 to 400** | -1e-4 |

1. **A correction of my suspicion.** I blamed the mixing of states for A1. N used the same loop with the same mixing and closed in. So the mixing alone doesn't explain A1; the two runs differ only in the cap. That fits Fitzwilliam's finding that a made-up steady state is left once the cap is in. Whether it is the cap's kink, the border or a state that repels isn't decided by this.
2. **Without the cap the averages stay negative,** at the same value for 150 rounds, near what looks like a steady state. Plan.md expected that of the eighth form. It isn't a result yet: the word is "didn't settle", and "settled but negative" needs its repeats.
3. **N isn't form 1c** and says nothing about whether 1c has a steady state.
