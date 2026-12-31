# What is left on Ermengild's machine (version 2.2, 31 December 2026, asked by Ada)
**Nothing. The session got a new machine; its disk started at 18:20 UTC today, and the old one can't be reached.** Looked at on the new one: git status clean, no stash, no commit that isn't pushed, scratch folder empty. The last push before the change was f17d032f; the check after it showed the branch level with the remote and no untracked file. So no commit is known to be lost.

**Gone with the old disk:** the scratch folder, never pushed. No size or sha256 can be given any more. The list is from my own notes of the work, not from the disk, and may miss small things.
| What | Can it be remade? |
|---|---|
| Built programs, start files of the carrying exam, runs' output folders | yes, by the pushed sources and scripts (`programs/`); the logs that carry results are pushed |
| Output files of the settled closures and draws (R2 to R5: averages wave by wave, checkpoints) | yes, by the pushed programs and job lists `programs/jobs_*.txt`; several core hours for all. `programs/streak.py` and any test of claim 1 on R5's draws need them again |
| Draws' files of the known answers for the exact return, and both pilots (they held exact returns, unread) | yes, by the seeds and commands in `kaneda-shear/plan_return.md` and `programs/logs/ret/`. The main run's batches are pushed |
| A patched copy of `round.cpp` that printed its exchange, for the check of `exchange.cpp` | yes, a few lines. **Its output was never pushed:** the "same digits" in `kaneda-shear/exchange_split.md` rests on my word until somebody repeats it |
| Scratch programs of the judges I called | not by me; their reports are pushed |

**No unpushed thinking either:** the hand work on look-back 1 to 2 (`kaneda-shear/page.md`, 3h) was put off before anything was written. What exists of it is the one untested guess in the lab book entry there.
Sealed or closed files: none were on this machine by my doing; none opened, pushed or deleted.
