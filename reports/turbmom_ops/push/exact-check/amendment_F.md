# Amendment F: which box, and which heights (Aurelio, 26 December, 14:48 UTC). FROZEN WITH CONDITIONS
> **Judge:** Alaric, `judge/push_exact_check_amendment_F_gate.md` on the coordinator's branch (0d7e876c), on commit bb57f2e. The draft is in git at bb57f2e. F-a to F-e stand below word for word, marked *(F-a)* and so on. The draft's cut at y+ 30 is **struck**; `--low` stays in the program and isn't used here.

**What was known when this was written.** Nothing of mine: D and C aren't averaged, no flow number of theirs has been read, form 1c has met no true R. Of Bertrand's box A I have read the words of `status.md` and `howto.md` (which marks pass; at y+ 5 the coarser B
differs from A by +6.3% in rms v and +7.3% in -uv), and the *shapes* of the arrays in `A_pairs.npz`. No average of A has been opened.

**What happened.** The plan waits "until Bertrand's status page says that the marks have passed". They did not simply pass: M1, M2, M5 pass, M4 is undecided, M3 fails at y+ 5, M6 isn't settled. Ada released **box A only**, from y+ 30 up, with its label. B, C, D, E: "not yet".

**Why box A can't answer this question.** The exchange needs the pair averages of *every* wave in the box, at all heights, with two derivatives at both ends. A's file holds 31 heights and 5 x 9 waves. A's whole net (64 x 127 waves) is far beyond the bench. So it is D and C, or no answer.

## F1. Boxes: my own D and C are used (allowed by Ada, 26 December, 14:49 UTC)
*(F-a)* The coordinator allows D and C although the marks did not all pass (M3 failed, M4 undecided). This replaces two frozen sentences: 'S2 to S6 wait until Bertrand's status page says that the marks have passed', and for box C 'isn't averaged or looked at before the marks have passed, and isn't used if they fail'. Nobody had read an average of D or C when this was decided.
- *For:* the question isn't whether D is a well-resolved wide channel. D is a closed set of equations; N = -(L R + R L^H) holds in it at its own resolution, and both sides of the comparison get the same R, U and waves. So M3, which asks whether two resolutions give the same flow, doesn't touch the identity. M1 and M2, which ask whether the program obeys its equations, pass. E1 tests that again on D itself.
- *Also:* along the walls D's spacing (11.2 and 5.6 wall units) is finer than A's (15.0 and 7.5) and than B's (20.1 and 10.0), by Bertrand's plan. C's is A's (15.2 and 7.6). Across the gap D has degree 80, as B; A has 96.
- *Against:* M4 is undecided, and by the plan undecided isn't a pass. D holds about two streaks. So every word is about **the flow in D**, never about "a channel at Re_tau 150".
- *(F-c)* Beside every number of D or C: "One box at one resolution, without marks of its own: not known whether its averages are converged. The program's main box A: M1, M2, M5 pass; M4 undecided at y+ 5; M3 fails at y+ 5 and is undecided there and at y+ 15; not settled at y+ 5."
- *(F-c)* If M1, M2 or M4 of A fails after its extension, all words here are pending until the cause is found, repaired and judged.
- *(F-d)* C3 is done before a word is printed, for D and for C: the same command, written here, gives the hash of all snapshots on both machines; if the hashes differ or one is missing, U, rms u, v, w and -uv are compared as C3 says. Until then the word is pending. C's chain starts when D's last form has ended and before `word` is run on D. If it can't start by 26 December, 22:00 UTC, C isn't run, and that is said.
  The command: `cat RUN/snap_*.npz | sha256sum`. D: all 64 digits agree with `truth-library/files.md` (3ecfb825...f52963, 26 December), so C3 is done for D. C, mine: 3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0; Bertrand's C ended with the same 64 digits (checked here 26 December, 17:29 UTC), so C3 is done for C too.

## F2. Heights: as frozen
*(F-b)* Heights: as frozen, the whole gap for Q1 and Q3 and four bands for Q2. The words come from `tools/exact_check.py word OUT` without --low. --low is not run on D or C, also not after a failed check. The identity holds at every height of D; what is open near the wall is how close D is to a channel.

## F3. "A miss must exceed the error bars and the A-to-B difference together"
That difference doesn't exist for r and d: neither A nor B can be put into the bench. By F1 it isn't an error of this comparison. No substitute. A miss is a line crossed with noise, shift and numerics all added.

## F4. Program
`tools/exact_check.py word OUT`, unchanged in what it prints. The option `--low 30` was added for the draft and isn't run on D or C.
*Note, 26 December 15:05 UTC:* the first start of S2 on D ended after a minute, exit 137: four samplers setting up at once ran out of memory. No block was written and nothing was read. The set-ups now wait for each other; no number, order or setting changes.
15:09 UTC: the same at 64 modes, after all 48-mode blocks and four 64-mode ones (kept). The sampler no longer builds the pressure table, which it never used: block 19 made by both programs has the same bits.

## F5. What may be said
*(F-e)*
- *Misses:* "Given the true averages of the flow in D (pi x pi/2, Re_tau 150, at D's own resolution), form 1c's exchange misses [by more than twice] on [question]: r = .. +- .., d = .. +- .., line crossed: .. . So D's averages aren't a steady state of form 1c on D's waves."
- *Not shown wrong:* "On [question] form 1c's exchange isn't shown wrong for the flow in D, within these intervals. This isn't support."
- *No answer:* "No answer on [question], because [check, or: too noisy]." *Not converged:* "Numbers pending, [no word / the word survives three times the change]."
- *C beside D:* "The same test on C says .. ." If they differ: "The two flows give different words; the cause isn't known."
- Beside each: the label, E6, and "the wobble of the plane average would change r by .. and d by .. ."
- *(R4, added 26 December, judge Alaric, `judge/push_truth_library_CD_release.md` at 96d8a48b on the coordinator's branch; no line moves)* Beside each word also: "D (C) is a flow of its own, one resolution, not known whether converged. Against A: rms v and w at y+ 5 -17% and -14% (C: -9% and -7%), rms u in the middle -12% (C: +5%); box and grid both differ, the cause isn't separated. Neither a miss, nor its size, nor the height where it sits carries over to A or to a channel."
- *(Same day, the coordinator)* No word on D before Bertrand has written "released" for D: its drift, stress line and budgets must hold first (R1, R2 of that report).
**May not be said:** "a channel at Re_tau 150"; "near the wall of a channel"; "converged"; "confirmed by C"; that C against D measures an error; which part of the form is guilty; that pair equations fail; that the form's own solution is near or far; anything on friction, slopes, other speeds, rows or other forms.

**Prediction, as in the plan:** misses on Q3, r above 1.25; Q1 about even odds.

## F6. Waiting for the owner (26 December, 15:25 UTC)
**Refused:** the session's permission check (auto mode, reason given: "Sensitive Information Leakage") stopped one command that would have committed three changed program files and a status line and pushed them to this public branch, `claude/push-exact-check`, from a second checkout. Nothing was committed or pushed.
**What the option changes:** in `src/turbmom/exact_check.py` and `tools/exact_check.py`, with a test in `tests/test_exact_check.py`, form 1c's pressure table can be kept in temporary files on disk instead of in memory; h comes out with the same bits. It is needed for box C at 64 modes (estimated at 16 GB or more, the machine has 16). I know of nothing private in it.
Box D doesn't use it. Without an answer by 26 December, 22:00 UTC, box C isn't run (Ada).
**Answered:** the owner said yes to committing and pushing the option, 26 December, before that time. It is in the commit that adds this line; the 10 tests of `tests/test_exact_check.py` pass. Box C runs with it (`SCRATCH`), and with two samplers at a time instead of four (`JOBS=2`), for memory only. D was run without it.
