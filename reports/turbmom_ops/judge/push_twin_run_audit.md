JUDGE REPORT  mode=AUDIT  item=push/first-wall-test, the twin run  commit=0dd8bf08 (Mechthilda, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
What was cleared is what ran, as far as committed files show. The words follow the lines. They describe small nets, not the flow.

## (a) Cleared = ran: yes
- All 15 files match `hashes.txt`, whose hash (ae491d62...) is the one cleared at gate 4.
- Lengths recomputed from the pilot: all six agree. Steps meet the line.
- 9 spin-ups, 54 pilots, 84 production runs, four files each. All 147 end words share one hash, "done": no death or stop.
- Hashes pushed 23:40:59, reading 23:41:54. That this was the only look I can't show.
- **[minor]** Two guard files are identical (9x9, E2 and F5, run 5); the states differ, and six-digit rounding explains it.

## (b) Words: all follow
A, A_u, A_v, A_w: largest of 462 on 7x7, 9x9 and 24+24, so "twin differs". d: largest on the first two only, so "can't tell". Controls, net, motions and box words are right; bands add up to d; `results.md` copies the numbers rightly.
**[limits]** 24+24 borrows 7x7's controls (accepted at the gates). **[minor]** Two exact groups already differ by about .15% in A; no noise is subtracted.

## (c) Bulk speed: "can't tell" is right
On 24+24 the difference (.90%) is beyond V (.78%) but not the largest split. `results.md` should say so.
Single nets: "On 7x7 (-.72%) and 9x9 (-.50%) the twin's bulk speed differs (false in .2% of cases, 3.2% over measures and nets); on 7x7 with 24+24 motions it can't be told." "The guess has the size seen" goes too far: -.496 is just outside .5 to 2.

## (d) Worth
- **On the nets:** a real effect, in bulk speed about that of a 5% stronger exchange (-.57, -.49%).
- **For the flow: no number.** The exact flow misses the fine run by 4 to 15 times the twin difference, and more waves don't bring it nearer: d -6.2, -8.1, -7.3%, A 8.9, 13.1, 15.8%. The fine run has no finer check.
- **Pair closure on these nets: not worth doing as planned.** It says nothing about the flow and would probably decide nothing. A pass needs abs(e) + 2s <= .28% (7x7) and .25% (9x9), with 2s designed at .25%; Stop needs over 1% on both. If pairs lie near the twin (.5 to .7%), the word is "no decision" (a forecast).
- **Smallest change:** compare only on a net whose exact run first meets the frozen line for n (d 1%, A 2%, energies 10%). None here does.

## (e) Waves against motions
Not separated at 9x9: right. At 7x7 the printout says more than the page: motions alone move d by +4.0%, about half the gap; by arithmetic about 4.1% is left at 24+24, from waves. For (d) nothing changes: every net fails. It matters only for the cure: at 7x7, both.

## (f) Words
**May be said:** "On these nets, in this small box, scrambling the trio signs changes the mean shear by height by 1.1 to 1.6% and the energies by height by 2.5 to 9%, beyond both scatters."
**May not be said:** anything on a real channel, on pairs, on which rings; "bulk speed is the same" or "is lower"; "the box doesn't matter" (A and the energies move; length wasn't tried).
**For the owner:** "We could measure what scrambling does, about 1%, but only on grids so coarse that the grid itself is off by 6 to 8%, so this tells us nothing yet about real wall turbulence."

**Lab book:**
- *Reasoning:* "the pair closure is exact for random signs" is wrong as it stands: expected for many copies at fixed time; this twin is one.
- *Outcome:* add sizes, "on these nets, in this small box", and that bulk speed differs on two nets and narrowly misses on the third.
- *What broke, taught:* add that 5x5 to 9x9 brought no approach to the fine run, and that the planned pair test here would probably end in "no decision".

Still PROVISIONAL.

## Not checked
Sealed files, any replay; the run programs beyond hashes and gate reports; long averages against step; the fine run's convergence. No solve made; repository unchanged.
