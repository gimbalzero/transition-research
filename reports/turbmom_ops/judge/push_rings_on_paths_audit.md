JUDGE REPORT  mode=AUDIT  item=push/rings-on-paths  commit=a1bb14cf  (Richlind)

# VERDICT: UPHELD WITH LIMITS
The integral, its freedom from a cut and the -0.183 hold; my own programs give the same, and the same box result. The reading "matters", the "11 to 17%", and what is said for boxes and benchmark bands go too far.

## Findings
1. **(decides the limits)** "Matters" isn't earned by the second reading. The line's X was a share of M's *full* hand-over: "M's full value being the pair term" (`lines.md`, section 1). With memory II the pair term is only 1/1.507 of it. On the full value X is **-0.121**, on the first-order sum -0.127: the row "between". Only by the bare pair term (-0.183) is it "matters".
2. **(limits)** "23 to 36%" leaves out the box with nu .02, which is only in section 4: 9 to 17%. Mine: 10 to 17%.
3. **(limits)** That miss is for the hand-down rule with the run's energies put in. Fed like the flow (same feed and nu, own steady energies), the run is only 4, 6, 13, 15% below M at the four cuts (nu .05) and 1, 1, 2, 4% (nu .02). M's total energy is then 12% and 6% low. The report doesn't say so; the audit of endless-partners had asked for both numbers.
4. **(limits)** 11 to 17% is three placements of the rate, not a bound (point 3).
5. **(limits)** The published constant doesn't merely suggest "some" cancelling (point 6).
6. **(limits)** "A benchmark band under that can't be met by M for the right reason" doesn't follow (point 7).
7. **(limits)** M's viscous part "takes .02 to .05 off in 1..6": no log is committed. In my replay with their program (200 and 300 ages) it takes .04 off, **but doesn't settle** (change 0.2 after 60 rounds, lowest answer -7). It breaks down in 1..6 too.
8. **(limits)** "The path reading forgets too little" is a reading. Only ring plus place legs has a meaning; how it splits is a convention, and not all of the miss sits in the legs.
9. **(minor)** Lines, addendum and results came in one commit (19:24). The hash matches; the times 18:13 and 18:18 rest on the examiner's list.
10. **(minor)** Way A leaves +.033, and with other slopes +.054, beyond ratio 64. The report names only the first. By the letter that is a second "can't tell". Sorted by outer trio it is gone (-.004), so it is a matter of binning.

## Rulings
**1. The object: right.** By hand from the equations for averages of three, four and five swirls I get the same ring (six orders) and the same legs. Exact energies are held by dropping the equal-time change. The factors between ring, legs and pair fit: a wrong one would spoil the cancelling. The path legs carry the same strength that gives 1.72. The rate's back-subtraction acts on the same legs in both and drops out. C = G E is M's definition; what it misses against the exact average sits in the place legs, once. The exact side is an equal-time average, so places or paths makes no difference there. M's fourth order is complete: its self-consistent memory enters first with G0 inside h, each leg once; two legs at a time is sixth order.

**2. No cut: right for one exponential.** A uniform frozen carrying only turns phases, and a plain rate with white kicks doesn't notice. A memory that isn't exponential does, so the ring's G(t1+t2) no longer matches the legs. The claim is right for this way of expanding; the failure could have been seen on paper beforehand. The sum settles only if one slow wave is taken at all three corners together.

**3. The number: right; its use as a percentage is loose.**
| Mine (other sampling, own kernel) | ring + legs(places) | legs(paths) | exact - M |
|---|---|---|---|
| k^(-11/3), 2 seeds, 3 million trios | -.740, -.739 (± .002) | -.555 | **-.186, -.184 (± .002)** |
| k^(-4) | -.877 ± .018 | -.518 | -.36 ± .02 |
| k^(-10/3) | -.592 | -.604 | +.012 ± .002 |

(Two first runs were lost to rounding at d below 1e-5; repeated without those distances.)
*Placement:* with g = given rate over actual rate, M is 2g - .554g³ and the difference -.183g³. Relative to M: -5% at g = .71, -11, -13, -17% at the report's three, -33% where M's own correction vanishes. The same recipe applied to each side separately gives -13% whichever is used. So "about an eighth, 11 to 17% by three placements" is honest. First order misses M's own known full value by 3 to 5%; nothing says how far it misses the exact one.

**4. Lines.** Formally "can't tell": right, and said openly. Memory II was named beforehand as second, but took over only after its first number was seen. No line was changed.

**5. Boxes: they reproduce.** Own flow program (on a grid, 8 copies, twice their time) and own closure program:
| 1..6 | ln(run/M) at the four cuts | theirs |
|---|---|---|
| nu .05 | -.338 -.325 -.350 -.267 | -.335 -.323 -.343 -.261 |
| nu .02 | -.185 -.128 -.110 -.186 | -.184 -.113 -.090 -.184 |

- Same run, same waves, same feed; the memory is settled (6e-10), and transfer equals loss in the run.
- It is M's error as a rule for given energies **on these spectra**: about k^(-4.7) between 2 and 4 at nu .05, k^(-2.4) at nu .02. About .04 of it may be the viscous part (not settled).
- Cut-off: counting bent waves outside the box in h moves nu .05 by .01 to .03, but nu .02 by .06 to .15, to about zero at the last two cuts. So the nu .02 box says little.
- *The missed test* makes the boxes "can't tell" by their line. It tests P's program, not M. Its miss has the other sign, so it can't make M's error. My second program closes the gap for band 1..6; 1..8 and 1..11 weren't replayed.

**6. The constant.** At fixed flux it goes as (hand-over)^(-2/3). Taking 11 to 17% off moves 1.72 to 1.86 to 1.95, **away** from the measured range (our mark: about 1.45 to 1.79). That range asks for a true hand-over between 5% below and 30% above M's. So higher orders, or what this set-up leaves out, must undo at least half of the correction, and at the middle of the mark more than all. No contradiction: one order isn't the sum, and the boxes have other spectra. But the 11 to 17% can't be taken for M's error in an endless cascade. This is a comparison only; it sets nothing.

**7. For walls.** Follows: nobody may claim that a pair closure on paths is accurate because rings are small; agreement within a few percent isn't explained at this order. Doesn't follow: that M misses, or can't meet, any row. A row fixes the feed, not the energies; no mean flow, wall or lopsided average was in the work. The step from hand-over to a wall quantity is unknown.

## May be said
> "With exact energies held and one-exponential memory, the exact fourth order minus that of the pair closure on paths is one integral that needs no cut. For k^(-11/3) it is -0.18 pair terms, about an eighth of the closure's hand-over at that order (two hands)."
> "In a small box with steep spectra the exact flow hands down 23 to 30% less than the closure given the same energies (two hands), and 4 to 15% less than the closure given the same feed (one hand)."

**May not be said:** the closure is 11 to 17% wrong; rings matter for M (as an outcome); exact runs in general hand over 23 to 36% less; the boxes confirm the endless-range number; benchmark bands below 11% are out of reach; the constant supports the finding.

## Corrections, in exact words
*report.md*
1. Answer 2, "By the lines that is "matters" (over 15%)." -> "Over the bare pair term that is above 15%; over the closure's full hand-over, which the line had in mind, it is -12%: "between"."
2. Answer 3, last sentence -> "So: **at this order the exact answer lies about an eighth below the closure's (11 to 17% for three placements of the rate; other placements give more or less). Sign clear for k^(-11/3).** This is no estimate of the closure's error."
3. Answer 5, second sentence -> "One reading: on paths the closure forgets too little there. The split between ring and memory is a convention, so this isn't shown."
4. Answer 6, first sentence -> "**Exact runs show the same sign at full strength:** with the run's own energies put in, they hand over 23 to 36% less than the path closure says where spectra are steep, and 9 to 17% less in the one box with a flatter spectrum (nu .02). Against the closure fed like the flow they are 4 to 15% (nu .05) and 1 to 4% (nu .02) lower, in band 1..6 (judge)."
5. Verdict, "the usable reading says "matters"." -> "the second reading says "matters" or "between", depending on what it is divided by."
6. Section 4, viscous part, first two sentences -> "M's viscous part is left out. In band 1..6 it takes about .04 off M's error, but its memory doesn't settle there (judge); in 1..8 it breaks down."
7. Section 5, from "A benchmark band under that" to "I didn't test that." -> "Nothing follows for a benchmark row: rows fix the feed, not the energies, and have mean flow and walls. Taken alone this order would move the closure's constant from 1.72 to about 1.9, away from the measured one, so higher orders must undo much or all of it."

*book_entry.md*
8. Outcome, "`HINT` (own programs, not judged)." -> "AUDITED, upheld with limits."
9. Outcome, "-11 to -17% of the closure's hand-over depending on where the rate is placed" -> "about an eighth of the closure's hand-over at this order (-11 to -17% for three placements of the rate)".
10. Outcome, from "Exact runs in full boxes" to the end -> "Exact runs in full boxes, the run's own energies put in: 23 to 36% less than the closure where spectra are steep, 9 to 17% in the one flatter box. Against the closure fed like the flow they are 1 to 15% lower (band 1..6, judge). By the lines the outcome is "can't tell", because the memory named to decide failed; the second reading is "matters" or "between", depending on what it is divided by."
11. Broke on (2) -> "(2) Perhaps, in the closure: that what the path reading leaves out of a swirl's forgetting is harmless carrying. The split isn't unique, so this is a reading."
12. Unsure, first sentence -> "How much higher orders undo: this order alone would move the closure's constant from 1.72 to about 1.9, away from the measured one."

## Not checked
Boxes 1..8 and 1..11, random-sign runs, half steps; bands of section 3 and the factor 1.54; memory I's sum; the 3/2 for extra energy beyond counting powers; the measured constant's source (I used our own mark); the sixth order. The fed solves leave out the viscous part and are single runs, 240 ages. `verify_logs.py` not run: programs are stored as .txt. One search printed a line of `judge/small_box_part1.md`; I didn't open that file or use the line. Nothing was refused. Repository only read.
Programs and logs are beside this page.
