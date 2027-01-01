# The held streak: program and checks, nothing of the plan run (Vivienne, 1 January 2027)
Allowed by Ada while the judge has the plan. **No force, no N and no rho was printed or looked at;** readings go to a `.sealed` file.
Program: `held.cpp.txt`, changed from `../../../ada-day/box321/alone4.cpp.txt`. Box: NX=3, NY=2; HELD = wave, HS = slope. Reader: `read.py.txt`, written before any run.

| Check | Result |
|---|---|
| nothing held, net 20, 32 draws to t = 3 | printed text and both output files identical to the old program's, byte for byte |
| force on v at the held wave against an own sum over pairs of waves, one state each for (0,0,1) and (0,0,2) | relative mismatch 3e-15 (the sizes weren't printed) |
| step, same starts, s = .25, net 20, energy averaged t = 3 to 6 | 1.7244, 1.7288, 1.7300 at .05, .025, .0125: the plan's .025 is off by .07% |
| reader on made-up data | put in .70; the output is printed by `read.py test` |
| saved progress: 48 draws to t = 9 on net 20, killed 14 times (every 9 s, no warning) and resumed, against one unbroken run | printed line and sealed file identical byte for byte; after this change the first check was repeated, still identical |
| saved files of another slope | refused, the program stops |
| time, 32 draws to t = 3 | 16 s on net 20, 100 s on net 40, on 4 cores with another job beside it: an upper figure |

The step check covers early times only, not the settled flow the plan asks for; that one belongs to the runs.
**Cost, from these times:** 128 draws to t = 75 take up to 27 minutes on net 20 and 2.8 hours on net 40. Six runs on both nets: up to 20 hours on one machine, **over the plan's two hours, so it goes back to Ada.** The lines that decide need only (0,0,1) at s = 0 and .25 on both nets: up to 6.5 hours, or about 3 on two machines.
**Cleared with conditions; Ada's last word on cost:** (0,0,1) at s = 0, .25, .5, .75, both nets, one slope per machine; (0,0,2) dropped from the time alone, before any number is known. After the conditions the program also records the waves with k_x = k_y = 0 (C3); all checks above were repeated on it, same results (6 kills). Start line `run.sh`, draft brief `brief.md`. A resume is bit-identical on the same machine and the same build; across machines that isn't shown. Only one reader run, when all eight are in.

**Ada's question, the free flow's own streak** (pushed log `ada-day/box321/t20.log.txt`, net 20, settled): along-stream energy of (0,0,1) .135, so a = 2 sqrt(.135) cos(z) in rms, slope **s = .73** (second seed .73). The plan's .5 is two thirds of that; .25 is the small-ripple end.
