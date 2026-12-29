# Lines: four waves at a time on the hard cases (Oddny, 29 December 2026)
**Pushed before the program.** [partners.md](partners.md) worked on easy nets. These are the cases that broke earlier forms here (`lessons.md`: unequal losses first, unstirred waves first; `pace.md`: nets B and C).

**Base:** n = 10, families ring and all, exchange felt held, three draws, the same couplings as before. **One thing changed at a time:**
- *loss:* waves 1 and 6 lose at 5, the others at 1; F as before (4, 1, 4, 1, ...).
- *unstirred:* waves 3 and 8 have F = 0, the others as before. (Without exchange they hold nothing.)
- *uneven:* the F = 4 waves become F = 16.

R = c² theta*/(mean loss)² = 8 and 32, theta* = sum(nu F)/sum(nu). s = 4, rungs 7 to 12, rulers .6 and 1 times the largest F; **the worse counts, for every verdict, always.** Truth: 30000 paths, two steps, gate .5% in every energy, else more paths and said.

| Outcome for each case, family and R; every row that applies is reported | Verdict |
|---|---|
| worst energy within 5% at rungs 11 and 12, all three draws | near the truth |
| above 10% at rung 12 in two draws or more | **fails** by rung 12 |
| any energy of the cut below zero | impossible answer; reported by itself, whatever else holds |
| else | can't tell |

**Which limit is to blame, where it isn't near:** the same nets at n = 8, s = 4 against the *whole* ladder at rungs 6 and 7. Under 5% apart: four waves aren't what is missing at those rungs. Over 5%: they are. *This only speaks about rungs 6 and 7.*
**Shown for every cell:** both rulers, both rungs, the step from 11 to 12, which wave is worst, "all equal", residual.
**What it decides.** Near in all three cases on "all" at R = 32: next is a feeding mean flow. Fails on *uneven* with the whole ladder to blame: the rungs, tied to the ruler, are the wall, and that is what I work on next, not s. Fails on *unstirred:* serious, since between walls nothing is stirred, and Ada hears it at once.
**My guess:** loss near or can't tell; unstirred can't tell; uneven fails, and the ladder is to blame.
**Free choices.** The three cases, which waves, R, rulers, the lines. None changed after a number.

---
# Added on Ada's advice, before any of it is run (29 December 2026)
The truths of the three cases above were still running and none had been read.
- **Case *both*, read first of all:** losses 5, 1, 1, 5, 1, 1, ... (waves 1, 4, 7, 10 at 5) *and* waves 3 and 8 unstirred. This is where the project's other forms broke. Same families, R, draws, rungs, rulers, verdict rows and blame reading.
- **Yardsticks, on every net of all four cases and of the base** ([partners.md](partners.md)): "all energies equal theta*", and the **pair closure with whole memory** (the direct-interaction equations, steady, every wave with its own two-time average and its own answer to a nudge; no number in it). `pairs.py.txt`. Its controls: energy balance to 1e-6; no exchange gives F; half the step and twice the time range move no energy by .5%.
- **How they are used:** beside the four-waves cut in every table, on the same truth. *A cut that is near the truth but no nearer than the pair closure has bought nothing on that net,* and I say so for each family and R: "nearer" means a smaller worst miss in all three draws, worse ruler, rung 12.
- They set no line, and nothing is changed because of them.
- *Control not met as written (noted before any comparison with a truth):* the energy balance is 5e-5 at R = 8 and 2e-4 at R = 32, not 1e-6. It falls fourfold with each halving of the step (`pairs_check.log.txt`), and from step .01 to .005 no energy moves by more than .09%. Step .005 is used; the 1e-6 was asked of a method that can't give it at this cost.
- *Redo, written before any cut was read:* 12 of the 36 truths of the first three cases were at or above the .5% gate with 30000 paths. They, and any of case *both* that fail it, are redone with 100000, and their cuts and yardsticks with them. The first set stays in `hard_truth_first.log.txt`.
