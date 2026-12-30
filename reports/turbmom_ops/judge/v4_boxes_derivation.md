JUDGE REPORT  mode=DERIVATION  item="v4 small boxes"  commit=02ee88ff3   (Yngvild)

VERDICT: UNSOUND (as worded: claims 3 and 4, the table's left column as an "error", and the list in 5). The counting arithmetic is SOUND WITH LIMITS.
Reason: the scheme does not say what goes on the faces of its boxes, so "limits in form" and "forced" are not shown, and two points already in our record cut against it.

Files are under reports/turbmom_ops/. "page" = push/v4-mean-and-swirls/boxes.md. Each finding is marked decides / limits / minor.

FINDINGS

1. [decides] The box problem is not defined (page s.1, s.3).
 - A box of "heights around y_j" above the wall box has an artificial bottom, and also a top. "In each box the full equations" needs the whole fluctuating velocity (or stress and pressure) on both faces.
 - Section 3 passes only plane averages (down) and a stress (up). The bottom face is not mentioned, nor the fluctuations on the top face, nor pressure. None of this is in "Choices nothing forces".
 - Neighbouring boxes are separate periodic fields of different widths, so they cannot be matched point by point.
 - Readings that give different schemes:
   (a) Only the edge value of the plane average is imposed and the profile below evolves in box j. Or the whole profile is imposed from box j+1, which does not reach box j's depth.
   (b) The larger box takes the small box's stress in place of its own resolved stress at shared heights, or adds to it. The second counts sizes twice: for B = b = 8 boxes j and j+1 both resolve y_j/4 to 8 y_j.

2. [decides claim 3] "With B and b large each box is the full flow, whatever the drain" is false. B and b widen and refine a slab; its faces stay. It becomes the full flow only if the overlap also grows to the whole depth. The page calls the overlap a third border and has no power for it. Then every box is a whole-depth simulation and the saving goes. "Limits in form" is shown for the plan width and the grid at most, and not for the set.

3. [decides claim 4] "Forced by continuity of the velocity" does not follow.
 - Continuity holds within one velocity field. Box j and box j+1 are two different realisations. Setting one's plane average equal to the other's average over some footprint is a coupling choice (which footprint, which filter).
 - A periodic box has a uniform plane average. It cannot carry a velocity that varies above it, nor the v that goes with that variation by continuity. Box j+1 is only twice as wide as box j and resolves swirls down to y_j/4. So much of what it hands down is not "far larger" than box j.
 - "Up: momentum": in the time mean, the total stress at an edge is already fixed by the force balance. What the box actually hands up is an instantaneous one-number-per-patch history. Momentum balance does not say how a periodic box of another width is to take it.

4. [decides for the left column] r^-2 is a share of the SQUARED strain.
 - Gudny's binding wording (judge/v4_carriers_derivation.md, claim 3) is "a share r^-2 of the along-wall squared strain". The page drops "squared" in the table heading and s.2.
 - In amplitude the share is 1/r: .125 at r = 8, not .016. Gudny finding 11 has the dropped terms at relative order y/l.
 - Reading r^-2 as the size of an error needs a further, unstated assumption: that first-order effects of the left-out strain cancel on averaging. That is not shown.
 - The table therefore sets a squared quantity beside a linear one (share of stress). Neither is an error in U. The time-mean total stress is fixed, and no sensitivity of U to either share is given. The title "The errors" and "the drain's 6%" overstate. The 6% also takes the unknown front number as one.

5. [decides claim 5] Our record holds a test of "one stands for many", and the page does not cite it.
 - ideas/round_4/leontine/card.md is a ladder in which one real swirl pattern stands for all its neighbours, size by size.
 - ideas/round_4/test/severin.md (b) found that a big tile forces four small ones separately and the copies keep only the common part. The push from large to small is then about 1/4 of the right one (computed .22, .23, .24). It does not go away as the waves per tile grow.
 - Its standing "missing" item is "a form in which copies in step do not weaken the hand-over between sizes". Label: TESTED, not judged.
 - The mechanism carries over to way 2. Way 3 is aimed at it but is not shown to remove it.
 - Also: the page says Tancred's windows were parked "for want of a reason". severin.md has that form DEAD on energy (a loss of .142 against a gain of .225: push without paying); only the core idea is parked.

6. [decides claim 5] Noise, and a second assumption in way 3.
 - Copying one box's instantaneous stress to 4^n patches makes its random part coherent over the whole plane. For independent patches the variance of their mean is 4^-n of one patch's. So the larger swirls are forced far too hard at their own scales, in ways 2 and 3 alike. The page names no average or filter that prevents it.
 - "The stress the box would give under their profile" also needs that response to be known, including its history. Scaling with local friction needs the friction of a patch nobody follows. Measuring the response in one chaotic box is not specified or costed.
 - "Profile over it now" wants the small box to adjust fast. Adjacent levels differ in time by only a factor 2.
 - The carriers page's conditions are wider than "the same condition": settled, not chosen by the small swirls, short along the stream too. Its averaging is over a carriers' law that is not supplied.

7. [limits, claim 1] The counts leave out the wall box, so "good to a factor of several" is not shown.
 - boxes_count.py starts at heights 60 to 120. The page lists "a true viscous wall box" as left out.
 - On the program's own rule, one more level at y0/2 (same points, half the step) roughly doubles the all-in-step total.
 - A real wall box needs a finer grid and step than 7.5 and .75 wall units. My rough assumption (48 x 96 x 32 points, step .25, width 480) gives 2, 13 and 65 core hours at 180, 1000 and 5000, against the table's .26, 1.9 and 10. This is an estimate, not a timing.
 - Overlap, box response and averages are also out.
 - Top boxes overshoot the half-width (960-1920 at Re_tau 1000).

8. [limits] The comparison with a full simulation is not like for like.
 - Box spacing is y_j/8 whatever the viscous size: 3, 16 and 77 times few-and-rest's eta at the lowest, the 480-960 and the 3840-7680 boxes. These are coarse simulations with a drain.
 - The "full simulation" column resolves to k eta < 1.5 with step .25, and gives the whole flow. It is a different accuracy, so the ratios are not savings at equal answer.
 - "Exact motion" (title) does not hold with an unspecified drain.
 - "No model constant" (s.5) is unsupported: no drain is given.

9. [limits] "B below about 3 is no use" is too lenient on its own source.
 - Our note says small boxes are healthy up to a height of .3 to .4 of their width (secondary only).
 - Box j reaches 2 y_j and has width B y_j, so this asks B of about 5 to 7, before any overlap. The table's ratios 2 and 4 fail it.
 - The published evidence is for full-depth narrow boxes, not slabs.

10. [limits] The opening sentence. "Few enough: points ln Re_tau, work Re_tau" holds only with one box per level, which is the case that needs the further claim. It also needs fixed B, b and overlap to be enough at every speed (not shown), and leaves the wall box out. The later "only if a further claim holds" reads as if it did not bear on the work count. ln Re_tau work also needs each box's short run to stand for the long history its larger neighbour needs, which the page rightly flags as a further claim.

11. [limits, claim 6] The test is not decisive as written.
 - No patch size, profile depth, quantity, conditioning or pass line.
 - Some residual dependence is certain, so without a line tied to the mean flow it cannot pass, and it can fail trivially.
 - Conditioning on a flow followed whole is not the same as imposing a profile (Gudny finding 3b).
 - Passing would say nothing about findings 1, 5 and 6 or the overlap.
 - "Since the ratios don't remove it" is too flat: by the carriers page the geometric part does fall with r; the timing, back-reaction and long-streak parts are the open ones.
 - From memory, not checked: patch and quasi-steady near-wall tests are in print. Our own record names Carney et al. 2020, which the page does not.

12. [minor] Unlisted choices: square plan (length = width), footprint and filter of the average passed down, time-coupling order, wall box, averaging time, the face conditions.
13. [minor] Two quotations in the opening list are paraphrases inside quotation marks (few-and-rest point 4; splits S2). "Proves nothing" for agreement at two settings must be read as "does not prove"; S2 MAY NOT bars "no evidence".
14. [minor] "Blackboard road doesn't bind boxes": right for one box per level with a drain; with a box for every patch the page's own count (Re_tau^3) is inside that road.

Checked and right: the two powers (-uv spectrum k^-7/3 gives b^-4/3; equal energy per factor of size gives r^-2 of squared strain), each under its claim; B^2 b^3 points; Re, ln Re and Re^3 for the three counting rules as coded; B^2 b^4 and the factor 16. boxes_count.py rerun from a copy: identical to its log.

WHAT MAY BE CLAIMED, claim by claim
1. "Counting only interior boxes, one per height level, with B, b fixed and an assumed drain: points grow as ln Re_tau; work as Re_tau if run in step, as ln Re_tau only under further unshown claims; a box for every patch gives Re_tau^3." Limits: no wall box, overlap or response; top boxes overshoot; nothing timed. Not: "good to a factor of several", or savings over a full simulation at equal accuracy.
2. "If u and w hold equal energy per factor of size, swirls more than r times larger hold r^-2 of the along-wall squared strain of all larger ones; if the stress cospectrum falls as k^-7/3, swirls more than b times finer hold a share of order b^-4/3. Front numbers unknown; no power for the overlap." Not: these are errors, or errors in the mean flow.
3. "Stopping at a ratio because the answer looks right is a dial." Not: "the borders are limits in form" or "each box is the full flow" for the scheme as written.
4. "The scheme chooses to pass plane-averaged velocity down and stress up, as nested methods do; which patch, the drain, the face conditions and the pressure are not forced." Not: "forced".
5. "One patch's stress everywhere cannot answer a larger swirl's variation along the wall, and under equal energy per size this does not fade until the box is as wide as the flow. Adding the box's response might, on claims not tested; our own record shows copies in step weakening the hand-over." Not: that way 3 leaves an error that falls with B.
6. "It is not one equation for the mean flow; little is new; the patch claim is one untested thing that could be asked of a whole flow, once a line is written." Not: that the test is decisive for the scheme, or that the scheme is ready to be run.
Opening sentence, at most: "A stack of small coarse boxes, one patch per height, would have points growing as ln Re_tau and work as Re_tau by count; it is not yet a specified scheme, and whether it gives the mean flow is unknown."

NOT CHECKED: any paper (Tang & Akhavan, Sandham, Pascarelli, Flores & Jimenez, Lumley, Carney): our notes only. Leontine's check script and severin's .22-.24 were read, not rerun. Gudny's and Wendeline's own computations. No flow run, no benchmark row, no closed file opened; worktree unchanged. verify_logs.py not used (the log is .log.txt); the script was run directly on a copy.
