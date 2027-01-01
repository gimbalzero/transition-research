JUDGE REPORT  mode=DERIVATION  item="What shear alone does to a streak's drag" (push/shear-alone/page.md, Ada-0101-13)  commit=f823194d
Judge: Ermesinde. [O] my own algebra or run, [R] read in committed files, [M] from memory, unchecked.

**VERDICT: UNSOUND as worded; nothing to freeze.** The symmetry core of section 1 is right under conditions the page only partly lists. The table's early part reproduces. But section 3's main conclusion is about a different quantity than equation 4, and the table's last row is off because the angles are too coarse.

| Claim | Ruling |
|---|---|
| 1. Wide, lasting, weak streak: one viscosity | **upheld with limits** (a symmetry statement, well known in kind) |
| 2. Linear integral | **set-up upheld; "within 7%" and the S t = 8 row not upheld** |
| 3a. "Equation 4 is no accident: exact for a wide lasting streak" | **not upheld** |
| 3a. "close for like size" up to four shear times | **not upheld** |
| 3b. "Energy is lost for good" | **not shown** |
| 3c. "The streak adds no new unknown" | **only for a weak streak with slope across z** |
| "A demand every rule must meet" | **upheld, but not new and it separates no rules** |

## FINDINGS, most serious first
1. **DECIDES (3a). Equation 4 isn't about the streak's brake.** It reads B = k^2 tau_c/S with "B: half of B_a + B_v", the mean of the streak's and the roll's brakes (strength/page.md, section 3). Section 1 speaks of the streak's brake alone, and the page itself lists "the roll's brake" as not done. Split up, with viscosity .04 taken off (kicks/drag20b.txt, cut 16 [R]; division [O]):

   | net 20 | brake | over tau_c = .400 |
   |---|---|---|
   | streak (.532 - .04) | .492 +- .034 | **1.23 +- .09** |
   | roll (.367 - .04) | .327 +- .032 | **.82 +- .08** |
   | mean, used in equation 4 | .409 +- .024 | 1.02 +- .06 |

   (tau_c's own error isn't stated and isn't included.) The closeness to 1 comes from two misses that cancel. The quantity section 1 covers misses by 23%, nearly three errors. Symmetry of the shear arrow gives nothing for the roll: a roll's gradient dV/dz isn't a turn of the shear. So section 1 neither explains equation 4 nor is supported by the 1.02.
   Earlier support for "one viscosity on streak *and* roll" needs small strain and swirls born round (end_to_end.md section 2, judged with limits). That isn't this symmetry argument and doesn't hold with the full equations.
2. **DECIDES (3a). "Close for like size if swirls remember for no more than about four shear times" contradicts the page's own table.** At b = k without viscosity the ratio is 1.25 already at S t = 1, 1.29 at 2 and 1.59 at 4. By hand at S t -> 0 it is exactly 5/4, with or without viscosity [O]. Only the example viscosity .1 gives 1.13, 1.02, .96, 1.05, and there the ratio passes through 1 by a crossing. For streaks narrower than the swirls it is 2.1 to 3.7 (b = 2k, no viscosity). The box has viscosity .04 in the same units.
3. **DECIDES (2). The S t = 6 and 8 rows aren't converged, and the page reads the error as a result.** I ran the page's own program with 144 x 160 angles instead of 48 x 64, and my own program:

   | | page's output | finer angles, page's program | my program |
   |---|---|---|---|
   | nu 0, b .02, S t 8 | .975 | 1.001 | 1.001 |
   | nu .1, b .02, S t 8 | .944 | 1.000 | 1.000 |
   | nu 0, b .25, S t 8 | 1.155 | not run | 1.116 |
   | nu 0, b .5, S t 8 | 1.688 | 1.536 | 1.543 |
   | nu 0, b 1, S t 8 | 3.317 | not run | 3.17 |
   | nu .1, b .5, S t 8 | 1.859 | 1.596 | 1.608 |
   | nu .1, b 1, S t 8 | 2.884 | not run | 2.64 |
   | nu 0, b .5, S t 4 | 1.074 | 1.080 | 1.080 |

   "Finer angles and half step agree to .3%" was tried only at S t = 4, b = 1. At S t = 8 errors are 3 to 16%, over the 2% rule. This removes the false failure of the wide limit. Growth with time at b = k survives: 3.17 at 8, 3.71 at 9, 5.6 at 12.
4. **LIMITS (2). "Up to b = k/2 and S t = 4 within 7%" is false by a little:** 7.4% in out.txt, **8.0%** converged (nu 0). "Within 8%" is right at the tabulated values, for these two viscosities, this one-size round birth, a weak streak, and at one age. Summed over steady births with equal lives up to 4 it is 5.4% and -3.8%.
5. **LIMITS (1). Conditions missing from "exact".** With U = (S y + g z) along x and g even, a turn of the axes about x makes this plain shear of strength G; its mirror image forbids stress across G. Signs are right. Needed besides the page's list:
   - *The crowd's state must be unique,* or reached alike for each direction of shear, and mirror symmetric. Equations without a preferred direction don't by themselves give a state without one.
   - *A settled state isn't known to exist.* In endless plain shear swirls keep growing in size and energy, as the project's own pages say. Then there is no function nu_T(G): only G and nu are left, and nu_T depends also on age and birth size. What survives is "the same nu_T at the same moment for crowds of the same history".
   - *Width and time clash.* If swirls widen without end, every streak of fixed width stops being wide. The limit must be taken width first, time second. If the crowd itself holds streaks as wide as the one studied, as in the box, there is no "crowd much smaller than the streak" and the limit doesn't apply.
   - *"Lasting" isn't free.* Lift-up changes the streak unless a roll or force holds it, and a roll adds its own part to -<u'w'> (the 1/7 term of end_to_end.md section 2). In the wide limit, with swirls' memory fixed, both become small. In the box they aren't shown small: pair and memory run at like rates. Section 2 holds the streak by hand and has no roll.
   - Streaks endless along x and y.
6. **LIMITS (1). The drag is the slope of the stress, and the page never writes that.** With slope g(z):
   d/dz[nu_T(G) g] = [nu_T + nu_T' g^2/G] g_z.
   At finite strength the force on the streak isn't nu_T(G) g_z, and the crowd's stress on the mean varies across z as well. So "brakes with *exactly* the viscosity with which it drags on the mean" holds locally for the stress arrow. For the force and for box averages it holds only to first order in g/S, where the correction is of order g^2. If nu_T grows like G, the extra factor is 1 + g^2/G^2: 1.5 at g = S. The weak-streak sentence "the drag is nu_T(S) g" is right as a stress. Strong streaks also make the crowd uneven across z, which spreading mixes. The sign (loss for the streak) is right for nu_T > 0; symmetry alone doesn't give that sign.
   The page's own listed gap matters: a weak slope in *y* is met by nu_T + S nu_T', not nu_T. The one-viscosity statement is special to slopes across z.
7. **LIMITS ("demand"). True but already on file, and it can't choose between rules.** requirements.md R2 (line 13) asks independence of axes. Any rule obeying it, local in the gradient, meets the demand by construction, every plain scalar eddy viscosity included: mixing length, S-A, k-omega. A failure would show a faulty rule; a pass shows nothing. "Every rule" must read: in endless fluid, for crowds without a marked start. "Not found" in the search is too strong: end_to_end.md section 2 already says "one viscosity drags on the shear, on the streak and on the roll" and calls the earlier guess "exact in this limit".
8. **LIMITS (pairs).** "By symmetry" is right only for pair equations that (a) have no box or marked start, (b) treat the streak as a coherent mean flow, and (c) don't respond to being carried bodily. A wide streak of fixed slope has speed g/b, without limit as b -> 0; closures that are not carried correctly fail just there [M]. The page names none of this. It admits that nothing was computed.
9. **LIMITS (3b). "Energy is lost for good here without any swirl acting on another" wasn't tested.** The streak was held fixed. A positive drag on a held streak doesn't show that released energy can't return; without viscosity the linear equations can be run backwards. "Has no end" is seen to S t = 12 at b = k, not proved.
10. **LIMITS (3c).** nu_T(S) suffices only for a weak streak. A finite one needs the whole function nu_T(G), and spreading if the crowd is uneven. "Left unknown is one thing" is that function or history, not a number.
11. **MINOR.** "Later, and for narrow streaks, the streak is braked *harder* than the mean" fails in the page's own table with viscosity: .94 and .82 at b = 4, .97 and .93 at b = .5.
12. **MINOR. No blind prediction.** The expected 1 wasn't pushed before the run (owned). Since symmetry forces it, it checks the program, not the claim.

## Recomputed, section 2
My program uses other unknowns: v and w only, u from continuity; streak of small finite strength; spacing finer near kx = 0; 72 x 180 angles. Ratio streak/mean [O]:

| S t | b .02 | .25 | .5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|
| nu 0: 0 (by integral) | 1 | 1.013 | 1.055 | 1.250 | 1.965 | 2.350 |
| 1 | 1.000 | 1.012 | 1.050 | 1.251 | 2.094 | 2.555 |
| 2 | 1.000 | 1.009 | 1.044 | 1.287 | 2.448 | 3.151 |
| 4 | 1.000 | 1.012 | 1.080 | 1.599 | 3.682 | 5.177 |
| 8 | 1.001 | 1.116 | 1.543 | 3.171 | 7.47 | 11.0 |
| nu .1: 1 | 1.000 | 1.004 | 1.019 | 1.129 | 1.645 | 1.252 |
| 2 | 1.000 | .991 | .972 | 1.015 | 1.519 | .936 |
| 4 | 1.000 | .973 | .939 | 1.050 | 1.609 | .821 |
| 8 | 1.000 | 1.126 | 1.608 | 2.639 | 2.820 | 1.100 |

*Bookkeeping:* complete for drag linear in the streak. Both neighbours, both halves of the product, the ride on the streak, its slope acting on w, and pressure are in; changes of the wave itself enter only at the next order. *Start:* fair as one stated case, round and ignoring the streak. It isn't neutral. One moment, one size, one age is read, not a steady crowd. The choice matters at b = k: a mean over steady births of equal life 4 gives 1.38 (nu 0) and 1.02 (nu .1).

## Choices
*Owned:* round birth, one moment, one size, weak streak, viscosity .1. *Not owned:* reading at one age instead of over ages; the streak held from the swirls' birth on; "four shear times" and "k/2" as the edges of "close", picked from the table after it was seen; no roll present; equation 4 taken as if it were the streak's brake.
*Numbers:* none fitted.

WHAT THE RESULT MAY CLAIM
- "In endless fluid, for a streak much wider and slower than the swirls, endless along the stream and in height, and a crowd whose state depends on the local shear only and is mirror symmetric, the stress arrow lies along the total shear: -<u'v'>/S = -<u'w'>/g. For a weak streak its brake is then k^2 nu_T(S). This follows from the symmetry of the equations; it is requirement R2 applied to a streak."
- "For linear swirls of one size born round at one moment, the ratio of the two drags goes to 1 as the streak widens, stays within 8% up to b = k/2 and S t = 4 (viscosity 0 and .1 S/k^2), and at b = k runs from 1.25 to 1.60 without viscosity and from .96 to 1.19 with it (S t .5 to 4)."
- "At b = k without viscosity the ratio keeps growing, 3.2 at S t = 8."

WHAT IT MAY NOT CLAIM
- That equation 4 is explained, exact in any limit by this argument, or "no accident"; that the box's 1.02 supports section 1; anything about the roll's brake.
- "Close for like size"; "within 7%"; the .975 and .94 as physics; any S t = 6 or 8 value of out.txt.
- "Exactly" for the force on a strong streak, for slopes in y, in a box, near a wall, or for a settled endless shear, which isn't known to exist.
- "Lost for good"; "no new unknown" without "weak"; that meeting the demand speaks for a rule; that pairs were shown to meet it.

NOT CHECKED: tools/verify_logs.py on this item (program and output are .txt files, not a registered script and log; I re-ran the program directly at the points listed, and not its b = .25, 1, 2, 4 columns with finer angles); tau_c = .400, .495 and the error bars of the brakes (read, not recomputed); the split into streak and roll on net 40 (not found in a committed output); strong streaks and spreading beyond the algebra of finding 6; pair equations themselves; literature; whether a settled endless shear exists.

Ledger: change Ada-0101-13. judged: "with limits" (symmetry core upheld with limits; page unsound as worded). outcome: held in part. tested: "By symmetry for a wide, lasting streak in endless fluid; for narrower ones, linear swirls born round at one moment, weak held streak; recomputed by a judge with a second program." happened: "Ratio of the two drags 1.000 for wide streaks at all times to S t = 8 (the page's .975 and .94 came from too few angles); within 8% to b = k/2 and S t = 4; at b = k 1.25 to 1.60 without viscosity, .96 to 1.19 with viscosity .1; 3.2 and 2.6 at S t = 8. In the box, net 20, the streak's own brake is 1.23 +- .09 of the crowd's stress and the roll's .82 +- .08; only their mean is near 1." why: "shown: the stress lies along the total shear if the crowd's state is unique, mirror symmetric and set by the local shear. Shown: equation 4 speaks of the mean of streak and roll brakes, which this doesn't cover." taught: "The demand is requirement R2 applied to a streak; any frame-independent local rule meets it, so it separates none. Before explaining a number near 1, check which quantity it is and whether two misses cancel. Check convergence at the last time shown." open: "the brake on the roll; why the two brakes differ in the box; births spread in time; strong streaks (nu_T' and spreading); whether pairs meet it, computed; walls." proof: this report.
