# The program for pairs around a real streak, and its checks (Vivienne, 1 January 2027)
**Pushed before any settled state is read (C9).** Program: `first/around.cpp.txt`, products at points in z. Second program: `second/`, written by Ragna from [equations.md](equations.md) alone, direct sums in heights. Early numbers of the theory (t up to 12, far from settled) have been seen here and there; they are in the tables below.

| Check (C6, C7) | Result |
|---|---|
| s = 0 against pairs4 without the wave (0,0,1), net just off the round number (k^2 <= 8.0003), t = 3, 6, 9 | energy and N agree to 2e-10: **met** (1e-8). At k^2 <= 8 exactly, waves sit on the edge and rounding lets them in or out: 1e-5 to 1e-4 |
| my own third version, wave by wave, complex numbers, direct sums (`first/brute.py.txt`), small nets, streak on, 3 to 6 steps | nine digits, E, N and push, mean waves U_3, V_3 included: **met** |
| cosine against sine, and a phase between | same to rounding: **met** |
| exchange off, s = .75, against the exact program without trios among the swirls, 32768 draws, t = .15, .3, .6 | energy 13.727 for 13.726 +- .006; push -.082 for -.077 +- .007, -.309 for -.304 +- .007, -1.052 for -1.046 +- .006: **met** |
| what the exchange changes early, same draws with and without | push .0138 for .011 +- .003; .153 for .142 +- .005; .937 for .896 +- .007; energy within 4, 4, 1%. It must be exact only as t goes to 0; a wrong factor of 2 is ruled out at 13 errors: **met.** A run with a weaker start to show the ratio going to 1 was cut by time and not repeated |
| lowest average | -3e-7 to -2e-6 of the energy, from the step |
| energy account with the streak's work | open by 1 to 2% of the energy by t = 3 at step .075, half of it at .0375; the old program has the same (waves that leave the net between two steps) |
| **two programs,** K = 11, s = .75, mean waves alive, t = 3, step .0375 | E 2.0667 and 2.0694; push -.0923 and -.0911; U_3 -3.74e-4 and -3.71e-4; V_3 2.26e-4 and 2.23e-4. Carried to step 0: E .1%, push .7% apart: **met** as far as the steps allow |
| two programs, K = 8, s = .5, t = 6 | step .15: E 1.639 and 1.629, push -.1135 and -.1057; hers at .0375: 1.668, -.1099 |

**A bug found by the third version:** the past of a height that had just left the net was dropped although it still counts (5e-6 in E). Repaired before all runs above except the speed trials.
**What the step costs:** at .15, E is 2% low by t = 6. So step .15 alone can't carry a 2% statement; half the step is needed on the settled state.
**Page faults found by the second coder:** U_n and V_n are purely imaginary, not real; E is half of `<u'^2>`; waves (0,0,+-3) also swing at random beside their mean (both programs do so).

**Readings added after Petronella's ruling:** brake at the weights 0 and 2 beside 1/2 (true, net 20: .210, .247, .294 and .051, .074, .101).
**Known before the run, and against the theory:** Ada's `starve/page.md`: at net 8 with the longest wave out, true signs in the streaky trios give back only a third of what random signs take. It is an edge effect (gone at half the viscosity), but this flow lives near that edge.

**Next:** net 8, s = 0 and .25, step .15, past 8.1, to t = 150 or settled. No word can come from it.

## Yardsticks at viscosity .02 (09:33 UTC, queued, nothing read)
Asked for by Ada: at .04 the flow sits near the edge where viscosity puts it out, and there every small weakness is magnified. Exact held runs, nets 8 and 20, s = .25, .5, .75 (and 0 for the energy): `run02.sh.txt`, reader `read02.py.txt`. Seeds 171 to 178, brakes 191 to 198, half the step with seed 191 at net 20. **Yardsticks only:** if the held test moves to .02 it gets lines of its own, written before the theory is run there. Net 20 of the theory waits for Ada's `starve/lines_speed.md`.

## Net 20 is free to run (10:12 UTC); a faster program
Ada has lifted the hold: viscosity .04, plan as cleared, nothing changed. The .02 yardsticks wait until after it (queue stopped before it began).
**Faster program** `first/around_fast.cpp.txt`: same equations, products at points in single precision, 16 points at a time, and saving. Against the old one: net 8, t = 3, E 1.760638982 for 1.760638997, push -.108692263 for -.108692269; net 20, one correction less, t = 2.25, scalar against packed: E 1.885564251 for 1.885564387. The old program stays the reference. Resume: bit-identical (net 11, s = .25, stopped at 4.2, run to 6).
**A fault of mine, found here:** the plan says averages over a net period; the net 8 run printed once a period, always at the same phase. It is run again, printing every step.
**Order:** net 8 (s = .25, 0), net 20 s = .25 (the word), its companion s = 0, double step .3 at net 20 and half step .075 at net 8 for the step's error. Slopes .5 and .75 only if .25 gives no failing word. Reader: `settle.py.txt` (rule C1). Seen already: net 8 s = .25 by the old run.
**Step error at net 20:** the plan asks for half step on the settled state; I add the double step because it is cheap, and run the half step from the saved state if the difference could move a row.

**STATUS 13:29 UTC, net 20, s = .25:** alive, t = 80.6 of 90, expected end about 14:00. Odd: the container restarted at 11:42 (t = 52); resumed from the save at 45; since then the machine gives about 20 time units an hour instead of 50, cause not known. Saves every 9 units (2.1 GB, too large to push). By rule C1 energy and push are settled, the brake not yet. No word before the end of the run.

**STATUS 13:58 UTC:** net 20, s = .25 finished (t = 90), read in `result.md`: go on. Running here: step .3, then past 10.8, s = 0, half step at net 8. Slopes .5 and .75 go to machines of their own.

**STATUS 17:55 UTC.** The companion s = 0 at net 20 was killed at 17:06 (t = 22) for want of memory: I had started the budget step of 7 GB beside it. My fault, unnoticed for 50 minutes. It is run anew from the start on Halldis's machine, which is faster; here the half step at net 8 goes on. Ada, for the owner: no more budget runs looking for a cause. None will be started. The draws of seed 73 still running are the yardstick of the verification (rule in result.md), not a search; their budgets stay unread.
