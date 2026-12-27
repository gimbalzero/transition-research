# Second machine for grid A's controls and removals (Calliope, 26 December 2026)

**Decision (Ada, 26 December 08:45 UTC):** the 19 runs that come last in the plan's queue are done on a second machine, today. **Reason:** grid B needs 4.7 to 5.6 times
grid A's time per unit, more than planned, so its marked runs end between 23:30 and 02:30 UTC; the 19 need about 5 h on 4 cores and the stop is 05:00.
**What had been seen:** grid A's 17 marked runs had been read (08:44 UTC, [log](read_switch_A.log)) before this was asked. The list of 19 and its order are the judge's E2;
nothing was added or dropped because of what A showed. Program, settings, grid, lengths, start state and stop are the plan's; only the queue is split, so there is no new ruling.
Grid B stays on the first machine. The 19 in order: `edges_like_long`, `edges_far_x`, `long_SS`, `long_SWx`, each x 0.7 and x 1.3; `long_base`; the seven `_0`; `noWWW_0`; `far_both_0`; `cut_fine`.

## Commands, in this order
Branch `claude/push-switch-off-second`, started from the commit Ada names. Settings: `TURBMOM_PYTHON=$(which python)`, `TURBMOM_SESSION_URL` = your own session's link, `OPENBLAS_NUM_THREADS=1`.

1. `cd reports/turbmom_ops/push/switch-off`
2. `sha256sum second_start_A.npz` must give `e3f666fceedb8910d28985d9898c22385b31ce7c02eff5c689855aa40c20cc4c`. It is the first machine's start state, committed (2.2 MB): nothing is remade.
3. `python second_machine.py check` (about a minute on 4 free cores; it builds the program itself). **It must end with ALL PASS before anything else starts.** It runs the first time unit of four
   runs (base, other band edges, long box, cut band) and compares the mean flow and four stresses with the first machine's numbers in `second_first_unit.npz`. Limit: 1e-5 of each one's largest value (double against single precision here: 1e-6).
   "Identical" is expected on the same kind of processor, not required. If it fails: start nothing, change nothing, tell Ada and Calliope what it printed.
4. `mkdir -p $HOME/switch_second`, then
   `../../../../tools/run_resumable.sh $HOME/switch_second/prod $HOME/switch_second/prod.log "$HOME/switch_second/A/spin.npz" -- python second_machine.py run $HOME/switch_second 4`
5. In the background: `python second_machine.py watch $HOME/switch_second 1.9`. It pushes every 30 minutes and ends when a run dies, when all is done, or after 1.9 h: then start it again.
   After a restart of the machine, repeat 4 (it goes on from the last saved unit, bit for bit) and 5. Never two launchers at once.

6. **After all 19 have ended** (`DONE exit` in `prod.log`), from the commit Calliope names: `mkdir -p $HOME/switch_second/blowup`, then
   `../../../../tools/run_resumable.sh $HOME/switch_second/blow $HOME/switch_second/blow.log "$HOME/switch_second/blowup/*.json" -- python blowup.py all $HOME/switch_second`
   It checks the energy of the removals that lived, tests every case, and does the long runs, about 2 to 4 h. It goes on where it stopped if step 6 is repeated. Every 30 minutes copy `blow.log` to `blowup.log` in this directory
   and push it with one line in `second_status.md`; the last push also takes `blocks/A_*_long.npz`, unread. `blowup.log` holds how long runs lived and an energy figure, no flow number: it may be read.
7. **After step 6 has ended** (`DONE exit` in `blow.log`): the controls' energy, under 1 h (Ada's decision, end of [blowup.md](blowup.md)):
   `../../../../tools/run_resumable.sh $HOME/switch_second/energy $HOME/switch_second/energy.log "$HOME/switch_second/blowup/energy_A_*.json" -- python blowup.py energy $HOME/switch_second A controls`
   Then copy `energy.log` to `energy_controls.log` here and push it. It holds states and energy figures only.

## Push
- `second_status.md` (three lines) and `blocks/A_NAME.npz` (5-unit averages of finished runs): the watcher does both. They hold all that the reading needs. The last push: `ship.sh --final`.
- A run that dies or blows up is told and left as it is, not repeated by hand or with other settings. What happens to a **removal** run then is ruled in [blowup.md](blowup.md) (B1 to B5) and done by step 6 only; a control is never repeated (B5).
- Tell Calliope and Ada when all 19 have ended, or at a failure, stall or surprise.

## Never
- Read, plot, print or describe an average, or run `read_switch.py`: Calliope reads all controls together, on the first machine. States only.
- Push whole fields (`$HOME/switch_second`); keep them until Calliope has read the averages. Change a program, setting, list, order or the stop. Run anything of grid B.
- Push to `claude/push-switch-off` or to any other branch than your own.

## How they come back
Calliope takes in the branch and runs `second_machine.py join`, which turns the averages into files the frozen reading program takes. Tried on two finished runs: same readings to rounding.
