# Exact motion in small boxes, one size range at each height (Solvor, 30 December 2026)
**JUDGED (Yngvild, [report](../../judge/v4_boxes_derivation.md), whose wordings bind): UNSOUND as worded; the counting is sound with limits.** These words replace the text below:
- *At most:* "A stack of small coarse boxes, one patch per height, would have points growing as ln Re_tau and work as Re_tau by count; it is not yet a specified scheme, and whether it gives the mean flow is unknown." What goes on the top and bottom faces of a box, and the pressure, isn't said.
- *Counts:* "Counting only interior boxes, one per height level, with B, b fixed and an assumed drain: points grow as ln Re_tau; work as Re_tau if run in step, as ln Re_tau only under further unshown claims; a box for every patch gives Re_tau³." **The cost table is no comparison at equal accuracy:** the boxes are coarse simulations with a drain, and the wall box is missing. With one, by the judge's estimate, about 2, 13 and 65 core hours at 180, 1000 and 5000.
- *Shares, not errors:* "If u and w hold equal energy per factor of size, swirls more than r times larger hold r^-2 of the along-wall **squared** strain of all larger ones; if the stress cospectrum falls as k^(-7/3), swirls more than b times finer hold a share of order b^(-4/3). Front numbers unknown; no power for the overlap." In amplitude the first is 1/r. What either does to the mean flow isn't known.
- *Withdrawn:* "limits in form", since the faces of a box stay whatever B and b; "forced" in section 3: "The scheme chooses to pass plane-averaged velocity down and stress up, as nested methods do; which patch, the drain, the face conditions and the pressure are not forced." Also "no model constant", and "good to a factor of several".
- *Missed in our own record:* **Leontine's ladder of standing copies** (`ideas/round_4/leontine/card.md`, 25 December) is this route, worked out further. Its examiner (`ideas/round_4/test/severin.md`, tested, not judged) found that one patch standing for four takes only the common part of the push from the larger swirl: about a quarter of the right one, and more waves in a patch don't mend it. Parked there for "a form in which copies in step do not weaken the hand-over between sizes". My third way is aimed at that and isn't shown to mend it.
- *One patch's stress for all* also makes chance alike over the whole plane, so it pushes the larger swirls far too hard at random.
- *The test on patches* isn't decisive: no patch size, no line, and it says nothing on the points above.

**As it went to the judge.** **By hand and by counting ([log](logs/boxes_count.log.txt)); no flow run, nothing timed.** Question from Ada: how *few* like-sized swirls must be followed, are the borders then numerical limits, which coupling is forced, and what does it cost?

**Answer in one sentence.** Few enough: points grow as ln Re_tau and work as Re_tau; the borders are limits in form, but how fast their errors fall rests on claims, and one patch may stand for all the others only if a further claim holds.

**What we have read against that sentence,** first:
- *It has been done in print, with models.* Nested LES: a small box at the wall under a coarse one, coupled by matching averages; the authors give a cost of order ln Re_tau, or none (Tang & Akhavan 2016). Wall patches under a coarse simulation (Sandham and others 2017); blocks sized by height (Pascarelli, Piomelli & Candler 2000). *Seen as search summaries only.*
- *Ours:* "A moving border makes every choice harmless with any stand-in, none included. It rescues the answer and leaves the theory idle" (`few-and-rest`, unjudged). "The same at two borders" doesn't show it is right (`splits_derivation`, judged). Letting followed swirls stand for others was parked for want of a reason (Tancred's windows, same page).
- The blackboard closes "following real motion through the whole depth", since cost grows as the square of the speed. That is a count for the whole depth at once; it doesn't bind boxes.

## 1. The scheme
Heights in factors of two, y_j = 2^j y_0, from the wall layer (y_0 about 60 wall units, viscous down to the wall) to the middle. Box j: heights around y_j, periodic along the wall, width B y_j, smallest swirl followed y_j/b. In each box the full equations. Not followed: swirls wider than the box, and finer than the grid.

## 2. The errors
| ratio | far larger left out, beyond their profile: share r^-2 of the along-wall strain | far finer left out: share of the stress, b^(-4/3) |
|---|---|---|
| 2 | .25 | .40 |
| 4 | .06 | .16 |
| 8 | .02 | .06 |
| 16 | .004 | .03 |

*The numbers in front are not known;* the table takes them as one. With a simple made-up spectrum the right column is .17, .07, .03, .01.
- **Larger.** r^-2 needs equal energy in each factor of size (a claim). It counts strain along the wall only; the carrier's profile must be handed over (section 3). Published small channels look right up to a height of .3 to .4 of their width, so B below about 3 is no use (search summary).
- **Finer.** The power is the k^(-7/3) fall of the stress in small swirls (Lumley, by dimensions; a claim). Swirls just finer than the grid are like-sized with those just above it. So the drain's form matters near the grid at any b. Its effect on the stress falls with b only if what small swirls do fades towards larger ones.
- **A third border:** in height. A swirl at the edge between two boxes belongs to both. The boxes must overlap by some factor; I have no power for that error.
**So are they limits or dials?** Limits in form: with B and b large each box is the full flow, whatever the drain. Dials as long as one stops at a ratio because the answer looks right. They must be moved, each by itself and at least twice; agreement at two settings proves nothing.

## 3. Which coupling is forced?
- **Down: the velocity.** The plane average in box j (u and w at each height) is the far larger swirls' local profile. At the edge it must equal the larger box's velocity there, at each instant. Forced by continuity of the velocity.
- **Up: the momentum.** The larger box feels the stress at that edge. Forced by the momentum balance.
- **Sideways: nothing forces it.** Box j + 1 stands over four patches of the size of box j (over 4^n, n levels down). Three ways:
  - *A box for every patch.* Then nothing is saved in the small ones: work grows as Re_tau³, like a simulation of everything down to y/b.
  - *One box's stress used everywhere.* The other patches lie under another part of the large swirl, and their stress should differ. A swirl that varies along the wall then feels no matching change of friction. *This error doesn't fall with B:* swirls of each larger size have as much speed as the last, under the same claim as above. It goes only when the box is as wide as the flow.
  - *One box's stress and its answer to a changed profile.* The other patches get the stress the box would give under their profile. Then what is left out does fall with B. It rests on this **claim**: the small swirls of a patch depend on where they are only through the profile over them now. That is the same condition as on the [carriers page](carriers.md), and long streaks may break it. The answer has to be measured in the box while it runs, or got by scaling with the local friction, which is one claim more.
- *The drain below the grid:* not forced.

## 4. Cost
Points in a box: B² b³, the same for every box. So points grow as ln Re_tau. If all boxes run in step for 50 of the largest swirl's times, the lowest one sets the work: it grows as **Re_tau**, not ln Re_tau. If each box runs only for 50 of its own times, work grows as ln Re_tau; that needs the third way above and more, that small swirls needn't follow the large ones in time.

| Core hours, B = b = 8 (counts) | all in step | each its own time | a box for every patch | everything followed (`few-and-rest`) |
|---|---|---|---|---|
| 180 (2 boxes) | .3 | .1 | .8 | 21 |
| 1000 (5) | 1.9 | .3 | 280 | 6 600 |
| 5000 (7) | 10 | .4 | 23 000 | 1.4 million |

- At 180 there is hardly a stack: two boxes. The gain starts where there is a log layer.
- Work goes as B² b⁴. At 1000: .03 hours for ratios of 4, 1.9 for 8, 120 for 16. **So getting the drain's 6% down to 2 or 3% costs sixteen times more.** The finer border is the dear one.
- Left out: the overlap, the answer of the box, the running averages, and a true viscous wall box. Good to a factor of several.

## 5. What it would be, and wouldn't
- *Nothing fitted* if both borders and the overlap are moved until the answer stops, and the claim on patches is stated. Slope, strength and rotation come out of the full equations.
- *Not one equation for the mean flow.* It is a simulation of parts of the flow, held together by continuity, momentum and one claim. Whether that may count as "the equation" is the owner's to say.
- *New here,* as far as I know after a shallow search: no model constant, borders as limits, and asking what is forced. The scheme itself isn't.
- **First thing to test:** the claim on patches, since the ratios don't remove it. It can be asked of a flow followed whole, without building any stack: does a patch's stress, given the profile over it, still depend on anything else about the larger swirls? That would need lines and a judge.

## Choices nothing forces
Factors of two; heights and widths tied together; periodic boxes; y_0; the drain's form; the overlap; which patch is followed; the speed relative to the box used in the count (5 u_tau). Those marked limits must be moved; the claim on patches can't be moved, only tested.
