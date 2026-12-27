JUDGE REPORT (Wigburg)  mode=AUDIT  item=push/truth-library/report.md  commit=fb06e0df
VERDICT: **UPHELD WITH LIMITS.** The averaging program does what it says, and the equations are solved. One number in the grid paragraph is wrong, five sentences say more than the data, and published figures are still readable in the pushed branch.

## 1. The averaging programs: no fault found (this carries the verdict)
I read `chdns_stats.py` and `chdns_waves.py` line by line, and wrote my own averaging. It integrates the wall functions up from their definition, writes out every wave with its mirror, takes plain means in space, and solves the pressure separately. It imports nothing from the project.
- **Three random divergence-free fields** (Re_tau 40, 13 x 19 waves, moving frame). Every quantity in the profile, budget, spectra and pair files agrees to 1e-7 or better (single precision), except the two below. This covers the half-spectrum factor, kx = 0, the signs of both mirrors, fluctuations about the momentary plane mean, and each budget term with its sign. The production by the momentary cross-stream mean is there.
- **`rate`**, on a field after 60 small steps: agrees with my own difference in time to 1e-6.
- **`pp`** differs by 5 to 8e-4 in my tests. The likely reason: it holds only the pressure waves of the run's own set, my own holds all. Harmless, not stated (minor).
- **Waves file**: 6e-8 against my amplitudes, wall frame, across one resume. **Bars**: 9e-8 for vv on made-up windows; the pair bars I only read.
- **A itself:** from the one state of A in git (t = 40), U agrees with A's file to 5e-8; stresses, two productions and the vv loss agree to 5e-5 or better, the size of the packing.
- **Pushed files agree with each other:** spectra add up to the profiles (1e-7), pressure-strain adds to zero (5e-9 or better), no gaps in time.
- **A trap** (limits): `R` holds one of the mirror waves. To add up to a stress, a pair entry counts 4 times (kx, kz both not 0) or 2 times (one of them 0). howto says "not summed over mirrors" but not the factors.
- Turbulent transport and viscous diffusion go through the heights of the grid, so they aren't exact. The error was 4e-3 at degree 32, 9e-5 at 48, 1e-7 at 72 in my field.

## 2. The simulation
- All checks replayed in 25 s: output as in the log; five tests pass. Products are integrated exactly in all three directions (I counted the degrees).
- **My own test closes a gap.** The project's budget check uses the same kernels for the flow and for its reading. I put the flow into the Navier-Stokes equations with my own derivatives and pressure: residual 7e-5 (u), 3e-6 (v), 6e-6 (w) of the advection. So pressure, no-slip, driving and time stepping are right.
- **What could still pass every check:** too few waves; and an error of the time step at the production step. The quoted 0.08% is in no log. A's energy line (-0.17% over 200 units) limits it, together with chance. Nothing separates A's own grid error.

## 3. Marks and box E
- With my own code: M1, M2, all 30 words of M3, and M6 come out as in `marks_t210.txt`. The committed programs give the pushed marks, small-box and E tables line for line (row guard replaced by "clear").
- Marks and averaging programs are unchanged since before the first average. The extension was the frozen one.
- **Changed after averages were seen, declared:** finer run dropped, use of A from y+ 30 up, B's files for the difference only.
- **Not declared (limits):** `chdns_reach.py`, which scores the plan's line of 100, was written two hours after the first marks (19f97d63). It looks at six heights, the lowest y+ 6. See finding F1.
- **E's word for the whole stands. Its count doesn't stand firmly (limits):** the program's blocks are 5.03 units long. With blocks of exactly 5, 10 are undecided and 20 "not seen to matter", instead of 8 and 22 (-uv at y+ 15 and 100 change). None becomes "it matters".

## 4. Findings on the report's sentences
**F1 (limits). "A: 168 at the least" is wrong.** Over all heights in A's own spectra file, v across the stream falls 84 times at y+ 0.8 and 92 at 1.2; it reaches 112 at 2.1. **A misses the plan's own line next to the wall.** B's least is 11, not 20. From y+ 30 up A's least is 274. The y+ 30 cut covers this, but "A: PASS" in `reach_t210.txt` can't stand for all heights.
**F2 (limits). "26 of 30 agree within 2%":** true of the values, and the frozen word is PASS. With their intervals only 21 lie inside; rms u at 15, 30 and 150, rms w at 15 and -uv at 15 reach past it.
**F3 (limits). "Comes from the nets, not from chance":** right that chance can't explain rms v, rms w and -uv at y+ 5. But A and B also differ in degree across the gap and in step length. May say: "from the different settings of the two runs (waves, degree, step)". Not for rms v at 15, which is undecided.
**F4 (limits). "A may be used from y+ 30 up"** was tested for U, rms and -uv only. In the B files, from y+ 30 up, pressure variance differs by 3.3% at y+ 30; pressure-strain and loss of uu, vv, ww by 3 to 6% of their largest value there; small terms (pressure diffusion, uv loss, turbulent transport of uu and ww) by 10 to 18%. The howto's rule, difference plus bars, is needed for these; the bare height cut isn't enough.
**F5 (minor). "Exact simulation ... checked":** the equations are exact, the solution isn't converged. The word may not stand alone.
**F6 (minor). "Error bars at most 1.3%":** 1.34%, and for the 30 marked averages only; single waves 10 to 16%.
**F7 (minor). Label of A:** the right words for the marks, but it doesn't say that the box question is undecided and that rms v at 15 is undecided too.
- "Probably makes up part of the M3 failure, perhaps most of it": a judged guess, marked as one, with "A's own error isn't known". It may stay.
- Box paragraph: supported at all stored heights (largest 3.7%).
- Table of small boxes: within the release (it is the one exception). It leaves out that C's rms u is 3 to 4% high from y+ 15 to 100, not only in the middle.
- "The data can only show where an idea is wrong": right, but only from y+ 30 up in A, and beyond bars and A-to-B difference together.
- "I know of no line-by-line reading": out of date with this audit.
- Baselines and a list of standard models don't apply: no rule is tested here.

## 5. Who may use what
| Files | Use |
|---|---|
| `A_profiles`, `A_budget_*`, `A_spectra`, `A_pairs`, `A_bars` | y+ 30 up; miss larger than bars plus A-to-B difference of that same quantity |
| `A_waves` | histories at y+ 30, 60 and the middle; one run, no bars given |
| `B_*` | only for the A-to-B difference |
| `C_*`, `D_*`, `start_C`, `start_D` | each only against itself, on the released terms |
| `E_*`, `start_E` | nothing further |

**May be said:**
- "A: direct simulation of a plane channel at Re_tau 150, no model in it; settled, not converged. Near-wall values open (M3 fail, M4 undecided at y+ 5); whether the box is long enough: undecided."
- "The idea misses A at y+ .. by .., more than its error bar and the A-to-B difference together." Otherwise: "not shown wrong here".
- "The averaging program was compared with an independent one on made-up fields: same numbers."

**May never be said:** "converged", "exact values", "the truth"; "A is right below y+ 30"; "the grid passes the line of 100 at all heights"; "A's box is large enough" or "E agrees with A"; "supported by" or "consistent with the data"; anything on a logarithmic slope, other speeds or other flows; C or D "as in a channel" or "honest near the wall"; one wave's miss as a result.

## 6. Published figures
[This section named places where published figures without a stated licence can be read or worked out. The coordinator keeps it out of this file and acted on it on 27 December 2026; the rest is the judge's text, unchanged.]
- M4 and M5 give rounded percentages without sign: a range, not a value. I found no published data file and no other unlicensed file among those pushed here.

NOT CHECKED: M4 and M5 (I don't have the published file); the snapshots of A to E and their hashes; bars of pairs, by my own code; that the runs used the committed program (no edit since 05:19 UTC on 26 December); run times and costs; the row guard; whether the source's terms forbid single figures. I made no run at Re_tau 150. One search for a number listed file names in closed folders, with line numbers only; I opened none. My scripts lie beside this report: own.py, test1 to test4.py, data.py, more.py, last.py.
