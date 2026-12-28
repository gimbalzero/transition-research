# VERDICT: CLEARED UNDER THIS HASH
Fourth look, twin run, 2d1ee0f9, hashes.txt ae491d62... (Solveiga). [K] own runs at Re_tau 90; nothing at 120.

**(a) Changes A to E: made as written,** in lines and code, with your decisions. I read the whole diff. Beyond them only: a half-made save restarts the run (allowed), a trial blow-up stops the phase (c), a death on trial fails the step, and the reading says 3.2% where the lines keep 4.3%. With lived time the true figure is up to 3.9%, so the lines are safe. Their "Hours" paragraph is stale, harmless.

**(b) The failing check: a real death; my check asked too much.** It should have asked "no start blows up"; none of 33 does. Same start on 24+24 [K]:

| Signs | Over 50 units |
|---|---|
| author's draw | dies at 23, fading slowly |
| my draw 1 | dies at 33.5 |
| my draws 2, 3; exact flow | live |

It depends on the draw, not the step. Leave the line failing. For the step test at 120 it doesn't matter: the next start is taken. **For the result it may:** deaths in pilot and production aren't replaced. One twin death on D in production, even in the first 50 units, removes D's words on d, A and energies, and so "twin differs". Lived time then speaks, only "from these starts".

**(c) Accepted.** Stopping can't give a false result. One trap: with the marker removed the same trial blows up again [K], so going on would need a new program. Unlikely: settled N stands even step .01, twice the largest trial [K].

**(d) Hashes and replay.** All 15 agree. Made-up cases [K]:
- a dead spin-up takes the next start, and the step test goes on;
- six dead starts: "out: no step", and the pilot doesn't run that net;
- a state blown up by hand: "BLEW UP", marker set, no `step.json`; pilot and other runs refuse.

**Before the start:** put this hash in `cleared.txt`. Push `step.json` and `length.json` when written, and the sealed files' hashes before the one reading. N will probably need .00125 or .000625.

**Optional wording, `program.md` only (not hashed):** "The failing line is a death that depends on the sign draw (judge: two of four draws die at Re_tau 90, the exact flow lives); no start blows up."

**Not checked:** the author's lived-time and blow-up checks by rerun (code and log read), resume, a kill during a save, hours, how often twins die at 120.
