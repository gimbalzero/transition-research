# Amendment F: which box, and which heights (Aurelio, 26 December, 14:48 UTC). DRAFT: needs Ada's yes and a judge

**What was known when this was written.** Nothing of mine: D and C aren't averaged, no flow number of theirs has been read, form 1c has met no true R. Of Bertrand's box A I have read the words of `status.md` and `howto.md` (which marks pass; at y+ 5 the coarser B
differs from A by +6.3% in rms v and +7.3% in -uv), and the *shapes* of the arrays in `A_pairs.npz`. No average of A has been opened.

**What happened.** The plan waits "until Bertrand's status page says that the marks have passed". They did not simply pass: M1, M2, M5 pass, M4 is undecided, M3 fails at y+ 5, M6 isn't settled. Ada released **box A only**, from y+ 30 up, with its label. B, C, D, E: "not yet".

**Why box A can't answer this question.** The exchange needs the pair averages of *every* wave in the box, at all heights, with two derivatives at both ends. A's file holds 31 heights and 5 x 9 waves. A's whole net (64 x 127 waves) is far beyond the bench. So it is D and C, or no answer.

## F1. Boxes: my own D and C are used (Ada decides)
- *For:* the question isn't whether D is a well-resolved wide channel. D is a closed set of equations; N = -(L R + R L^H) holds in it at its own resolution, and both sides of the comparison get the same R, U and waves. So M3, which asks whether two resolutions give the same flow, doesn't touch the identity. M1 and M2, which ask whether the program obeys its equations, pass. E1 tests that again on D itself.
- *Also:* D's spacing (11.2 and 5.6 wall units) is finer than A's (15.0 and 7.5) and than B's (20.1 and 10.0), by Bertrand's plan. C's is A's (15.2 and 7.6).
- *Against:* M4 is undecided, and by the plan undecided isn't a pass. D holds about two streaks. So every word is about **the flow in D**, never about "a channel at Re_tau 150".
- Every number carries A's label: "not converged, not settled; near-wall values open (M3 fail and M4 undecided at y+ 5)".
- C3 stays. If the sha256 of Bertrand's D snapshots is the same as mine (`status.md`), it is the same run and C3 holds by that. If not, their averages of D are needed.

## F2. Heights: only y+ 30 and up gives a word
| Question | Was | Becomes |
|---|---|---|
| Q1 | T summed over the whole gap, each wave | T summed over y+ 30 to 150, each wave |
| Q2 | four bands | the two bands 30-60 and 60-150 |
| Q3 | integral of B(y) over the whole gap | the same over y+ 30 to 150 |

All lines (0.8 to 1.25, 0.5 to 2, 0.25), intervals, checks E1 to E6 and the order of runs stay as frozen; E1 to E5 are read on the new heights too, the energy balance of E5 on the whole gap. r and d of the whole gap are printed once, marked "open, no word". In the table the bands below 30 are open and carry no star.
*What this costs:* the wall layer, where most of the production sits, gets no word. A miss there will be seen but not claimed. The partner sum still uses R at all heights, so near-wall errors of the *flow* reach both sides, but errors of the *form* there reach y+ above 30 too.

## F3. "A miss must exceed the error bars and the A-to-B difference together"
That difference doesn't exist for r and d: neither A nor B can be put into the bench. By F1 it isn't an error of this comparison. I propose no substitute, and that the report says so beside every miss. The judge may ask for one; the only one at hand is C against D, which mixes resolution with box size.

## F4. Program
`tools/exact_check.py word OUT --low 30`. Without the option the output is the same, byte for byte, as before (compared on made-up sums). `tests/test_exact_check.py`: a form spoilt below y+ 30 reads r = 1, d = 0 with the option and not without it.

**Prediction, unchanged in kind:** misses on Q3, r above 1.25; Q1 about even odds. Made before any data; less sure than before, since the heights where I expected most of the excess are now open.
