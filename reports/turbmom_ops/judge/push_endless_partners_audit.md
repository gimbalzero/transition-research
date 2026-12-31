JUDGE REPORT  mode=AUDIT  item=push/endless-partners  commit=5f458147  (Irmengard)

# VERDICT: UPHELD WITH LIMITS
A part of the pair closure's error does stay for like-sized swirls. The formula, couplings and smallest box survive my own programs. Too much is said on five points: the value and its error, "small", what happens at equal sharing, "foretells every box", and the earlier nets.

## Findings
1. **(limits)** The staying part's size is given ten times too sharply, and probably too small. Honest: **-2.5% (A, .9; range 2 to 3%) and -3.9% (B, .85; range 3 to 4.5%)**, not -2.1 ± 0.1 and -3.3 ± 0.1.
2. **(limits)** That error is only for the hand-down rule *with the true energies put in*. Fed like the flow, the closure misses by 0.3 to 0.7% at the highest shares and 1 to 2.6% at share .5. The book leaves this out.
3. **(limits)** "At equal sharing rings vanish" is wrong for the relative error (point 4).
4. **(limits)** `bandnet.log` has two more cuts for band 1..3: g = **-0.74** and **-1.22** (cuts 1 and 2). The report shows only -0.10 (cut 1/2). So "like-sized rings are small" holds for memory read at a fixed point only.
5. **(limits)** "Quarter of it" compares unlike numbers and fails above share .5 (point 4).
6. **(limits)** Lines, addenda and results are in one commit. That the lines came first rests on the examiner's own list.
7. **(minor)** With random signs, share .5 leaves -0.5 ± 0.1% (B) and -0.7 ± 0.2% (A) in the fit, not zero. The report quotes only the highest shares.
8. **(minor)** Net B at share .9 was tried and not solved; only .95 is reported so.
9. **(minor)** Errors divide by 19 where two controls are fitted (about 6% too small). All shares of one box use the same noise seeds and sign draws, so rows at different shares aren't fully independent.

## Rulings
**1. Formula and count: right.**
- *Ring formula.* I computed the exact series of a six-swirl net by moments and took the part that flips with one trio's sign, which needs no pair closure: -0.000310242779 both ways.
- *Fluid count.* I built couplings from real flow patterns averaged over a grid, both directions, and summed all 20,299 rings of the smallest box. Coherent rings: A -.0055, +.0028, +.0149, +.0194; B -.0266, -.0222, -.0057. Theirs: -.0053, +.0028, +.0150, +.0188; -.0261, -.0209, -.0054. Same within their sampling.
- *g s.* Right for given energies **and given whole rates**. g isn't a constant: it changes with spectrum, band and cut.
- *Share* = loss by partners over whole loss, averaged over waves. The page uses two: whole memories in the boxes, exponential in g. Share .9 there is .60 here, .85 is .60, .5 is .41.

**2. Boxes: sound.**
- *Replay* (own couplings, random program and pair closure; net B, share .5, L = 1): fed pair hand-down 18.698, theirs 18.698. Q2 with true signs -.040(1), at 0.4 of the step -.043(1); theirs -.041(1). Two random-sign draws -.013 and -.010; theirs -.005 to -.012. D about -.030; theirs -.032(2). No step error seen beyond noise.
- *Q2* is a fair test of the hand-down **rule** and was fixed in the lines as the one that can kill. It is not the error of the closure in use: true energies don't satisfy its own budget. The honest headline is Q2 **with Q1 beside it**.

**3. "A part stays": yes; the value is looser.**
- The limit doesn't rest on 342 partners alone. The first-order integral is already the infinite box and isn't zero, so a part must stay at small share. The boxes show it survives to .85 and .9.
- D jumps with box size as the ring sum on the same waves does. Taking that sum off and adding the infinite one (my reading, after the fact, stored numbers) gives for L of 1.5 and up:

| Net, share | D this way | Their mean / fit |
|---|---|---|
| B .5 | -.046, -.046 | -.043 / -.052 |
| B .7 | -.047 (one size) | none |
| B .85 | -.039, -.040, -.038 | -.033 / -.039 |
| A .5 | -.027, -.023 | -.018 / -.025 |
| A .7 | -.036, -.029 | -.021 / -.034 |
| A .85 | -.030, -.029 | -.020 / -.030 |
| A .9 | -.026, -.023, -.028 | -.021 / -.026 |

- **Honest range: 2 to 5% over all rows.**
- **"Small": earned only for the row the line reads** (highest share, B .85), where both ways are below 5%. If the line means the two ways must *agree* within 2 errors, it isn't met: they are 3.7 errors apart. At share .5 net B is at the line. "Like-sized rings are small" in general isn't earned.
- **First order:** good for B from L = 1.5 (D/ring 0.9 to 1.1). For A at .85 and .9 the box shows 1.6 to 2.5 times the ring sum. "Holds far beyond its due" is true for B only.
- **8 to 14%** is for band 1..2 only. The same spectrum over 1..3 gives 3 to 6%, over 1..4 the other sign. It is a hint about narrow bands, not about steep spectra.

**4. "More share, not more error": the reason is right, its end point is not.**
- I swapped energies and rates between low and high share. Ring/pair per share, A: -.076; with high-share *rates* -.074; with high-share *energies* -.030. B: -.124, -.113, -.071. So the energies do it.
- Towards equal sharing (.99 against 1) the ratio goes to -.006, -.013, -.027 for rates k^0, k^(2/3), k^2, not to zero. What vanishes is the hand-down itself, rings and pairs alike.
- *Quarter:* the count is right for equal spectra and shapes (two factors of one half). But the earlier nets were read with the same feed (Q1), so a quarter of Q1 must be compared. Net A: about -0.3 to -0.4% at share .5, against -0.24 ± 0.10% audited: fits. At .65 to .8 it gives -0.1 to -0.3%, against -0.57 ± 0.08% and -0.55 ± 0.09%: doesn't fit. Those nets **did** show a staying part (audit 7c32a409, made after this work began).

**5. Wide range: "can't tell" is right.**
- *Carrying:* right in the limit of a uniform, frozen slow flow. A trio's three phases then cancel, so rings must undo what pairs lose. It is a statement at first order.
- It says nothing about how good a closure read on the moving fluid is. That needs the full fourth order minus *that* closure's own fourth order, which wasn't computed. "+0.9 to -2.6" is the spread of a convention, not anyone's error. By the lines' own cut it is +4.3 to -0.7.

**6. Lines: kept.** All three hashes match. Addendum 1 adds a cut and decides nothing. Addendum 2 shortens one run, whose error (.24%) stays under the 1.5% asked. No outcome changes.

**7. Book entry.** Question, Reasoning up to "g s for given energies", and Taught (2) stand. The rest changes as below.

## Corrections, in exact words
1. Report, Answer 2, first sentence -> "**Among swirls within a factor 3 in size**, with the true energies put in, about -3.9% at share .85 (net B; 3 to 4.5%) and -2.5% at .9 (net A; 2 to 3%): below the 5% line there. Fed like the flow, the closure misses by 0.7% and 0.5% or less."
2. Report, section 2, after "(raw -0.06, +0.03, +0.11)" add "Cuts 1 and 2 give -0.74 and -1.22 for 1..3: for memory read on the moving fluid the like-sized part isn't known either."
3. Report, section 3, "**First order holds far beyond its due:**" -> "**First order is good for net B; for net A at high share it gives about half:**"
4. Report, section 3, "fits, so it couldn't see the staying part" -> "fits at share .5. At .65 to .8 the audit found -0.6 ± 0.1%, more than this count gives."
5. Report, section 4, "at equal sharing all of this vanishes" -> "at equal sharing the hand-down itself vanishes; the rings' part of it falls to 1 to 3% per share at first order, not to zero".
6. Book, Reasoning, last sentence -> "A uniform slow flow turns all three legs alike: at first order its rings are equal and opposite to the memory loss in fixed-point pairs. What a closure on the moving fluid leaves out was not computed."
7. Book, Outcome, from "Like-sized swirls" to "within 1.2 points." -> "Like-sized swirls (within a factor 3), true energies put in: a part stays, 2 to 5%, pairs too strong; about 3.9% at share .85 (net B) and 2.5% at .9 (net A). With the same feed the miss is 0.3 to 0.7% there. With random signs under 1% is left. The first-order sum on each box's own waves is within 1.2 points of every box, but gives only about half for net A at high share." Also "not judged" -> "judged, upheld with limits".
8. Book, Broke on, "Nothing broke for like sizes." -> "First order missed its trust line for net A."
9. Book, Taught (1) -> "(1) Most of the earlier fall with 1/N was the repeats; a small staying part was there too (audit)."
10. Book, Taught (3) -> "(3) More share doesn't mean more relative ring error, since energies even out. It doesn't go to zero at equal sharing."
11. Book, Unsure, "Steeper spectra at high share (first order says 8 to 14% in a narrow band)" -> "Narrow bands with steep spectra (first order: 8 to 14% for 1..2, 3 to 6% for 1..3)".

## Widest true sentence
> "For like-sized swirls in a box without mean flow, whole-memory pairs, given the true energies, hand down 2 to 5% too much, however many partners there are. Fed like the flow they miss by at most about 2.6%, and under 1% at the highest shares."

**May not be said:** rings are small in turbulence, or for closures read on the moving fluid; ± 0.1%; the error vanishes at equal sharing; steep spectra cost 8 to 14%; first order foretells the boxes in general; anything on the sign or size over a wide range, walls or mean flow.

## Not checked
Boxes above L = 1 and net A by my own random run; shares other than .5; the endless-range integral, its cuts and its flux constant (only the scaling and stored logs read); the loss-rate column; infinite box at finite share beyond first order. The swap and equal-sharing numbers use the examiner's band program; its ring formula agrees with mine on the box. `verify_logs.py` not run (programs stored as .txt).
One command was refused by a safety control because it also deleted a cache folder; I dropped the deletion and ran only the calculation. A first version of my random program read energies half a noise step late; fixed before the values above. No closed file opened, repository only read.
Programs and logs here: `series.py`, `net.py`, `ring_lat.py`, `run.c`, `mybox.py`, `mybox.log`, `cv.py`, `shareg.py`.
