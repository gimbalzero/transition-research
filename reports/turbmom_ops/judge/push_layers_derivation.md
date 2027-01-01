JUDGE REPORT (Theodwyn)  mode=DERIVATION  item=push/layers (Ada-0101-21)  commit=5fd43e4e (lines 52b34b71)
VERDICT: SOUND WITH LIMITS for the kick formula, the sums and the reading "between: the number". UNSOUND as worded for three things: c as a "share", "the rest lies in time" for the true flow, and "exactly nu_T in endless flow".
One sentence: the sum is right and reproduces, but the ruler failed its own check, the true flow's remainder isn't shown to be in time, and the brake statement leaves out conditions a judge already listed today for its twin.

| Claim | Ruling |
|---|---|
| Kick ratio formula, sums, errors | upheld |
| By the lines: .38, "the number" | upheld, 1.5 errors above the .33 line |
| c is the "share" the kick holds | not upheld |
| Pairs: only lasting kicks or the brake | upheld as bookkeeping |
| True flow: "the rest lies in time" (lab book, ledger, RESTART) | not upheld |
| w-layer braked by nu_T exactly | upheld only under conditions not stated |
| u-layer: d(-uv)/dS, "harder if faster than S" | same conditions; "harder if" is true by definition |
| A demand pairs meet by construction | two meanings; not shown for the one that matters |

My programs: /tmp/claude-0/s/755704392552/scratchpad/judge_layers/k.py (own route: wave lookup, full 3x3 kick tensor) and a few-line toy, shown in 8. The author's program replays out.txt bit for bit.

FINDINGS

1. [holds] Formula. The force on (0,ky,0) is -i ky (v u_i)(k). Pressure pushes along y only, so it leaves u and w alone. For independent partners the kick is ky^2 sum_q [vv(q) u_iu_i(p) + u_iv(q) u_iv(p)], p = k-q, over all q, both orders, each weight 1, also at q = p. Plus signs are right. It is the same expression as the lag-zero kick in ptens.cpp.txt. Partner terms per ky (ten phases, both orders): 20606, 18740, 16910, 15080. No wave is missing in any phase. The ky^2 cancels.

   | ky | .5 | 1 | 1.5 | 2 |
   |---|---|---|---|---|
   | state, true | 12.461 | 3.951 | 1.978 | 1.354 |
   | kick ratio, true | 4.694 | 2.387 | 1.734 | 1.472 |
   | c, true | .377 | .604 | .877 | 1.087 |
   | c, pairs | .565 | .841 | 1.061 | 1.110 |

   Errors from 8 groups: c .029, .016, .015, .030, as on the page. Partners up to k^2 = 5 alone give 4.77, so the cut at 20 hardly matters in this sum. What the cut does to the state itself isn't known.

2. [decides] The ruler failed its own check, and c isn't a share. lines.md: "round partners must give K_u/K_w near 1 (then c = .08)". They give 2.28, so c = .18. The page says so honestly, but keeps "share", and lab book, ledger and RESTART say "the kick holds .38" without the .18 beside it.
   - c has no zero at 0. A kick that favours nobody gives c = 1/(state ratio) = .08, .25, .51, .74. At ky = 2 a kick with no preference already passes the .67 line for "the kick makes the difference". The lines can be used at ky = .5 only. In pairs the same floor is .13, .29, .47, .56.
   - c above 1 (ky = 2, and pairs at 1.5 and 2) can't be a share.
   - Ratios multiply. In logarithms the kick covers .61 of the lean at ky = .5, the round control .33, so what pointing adds beyond the control is .29. In pairs .72 and .33. Nothing forces the plain quotient. The word happens to be "between" either way at .5.
   - 12.5 = 4.7 x 2.7 is safe. "The kick holds .38 of it" isn't.

3. [limits] What the control means. It keeps each wave's energy and makes it round across the wave. Equal energy on every wave gives 1.01. Energy set by size alone (one example) gives .95. So neither box nor formula favours u; the 2.28 comes from *which directions of waves* hold energy. The true pointing with energies evened out within size bins gives 1.85. So at ky = .5 the two together make 4.69, and neither alone does. The page's explanation is right. Its "round partners do nearly as well" at ky 1.5 and 2 holds in the true flow (1.52 and 1.40 against 1.73 and 1.47), less so in pairs (1.66 and 1.51 against 2.27 and 1.99).

4. [minor] Streak waves. Without them 4.69 falls to 2.30, a factor two: "half" is right for the ratio. They carry .54 of the kick on u and .05 of that on w. Of the excess over 1 they carry .65.

5. [decides] "The rest lies in time" isn't earned for the true flow. Its remaining 2.7 holds (a) partners that depend on each other, already at one moment, (b) how long kicks last, (c) the brake. The page says (a) is open under "Not settled". Yet the lab book writes "a factor 2.7 (pairs 1.8) lies in time", the ledger "For thick layers the rest lies in time", RESTART "the rest is in time". The project's own pages report that independent kicks hold only about .4 of the true roll (push-by-size/page.md, unjudged), so (a) can't be waved off. lines.md had named it too.

6. [holds, with limits] "In pairs it can only be kicks that last or the brake" is earned as bookkeeping. Pairs' equation for these waves has no shear term (v = 0), equal viscosity for u and w, no u-w mixing by mirror symmetry (my uw kick is 1e-20), and a kick built from independent partners. What is left of 7.90/4.46 = 1.77 is time shape and brake by construction. Limits: the two aren't separable factors, since the layer's own fading weights how long a kick counts. Stirring must be off or counted; "shear alone" is stated for the true record, and I found no run line for pairs in the files I read. It says nothing about which of the two, and can't be carried to the true flow.

7. [decides] The w-brake is exact only under conditions lines.md doesn't give. Right core: a slope W' of w makes the shear arrow (S, W') in the plane of stream and span. If the crowd's settled state turns with it, -<vw> = nu_T W', the force is nu_T W'' (rate ky^2 nu_T), and viscosity adds ky^2 nu. Needed:
   - *One settled state for each shear, reached alike for each direction, mirror symmetric.* Mirror symmetry excludes a stress across the arrow. "By symmetry" assumes this; the equations don't grant it.
   - *Endless shear has no known settled state.* Its swirls keep growing, so a layer of fixed thickness stops being thick. Then there is no nu_T(S), and "exactly in that limit" names a limit not known to exist. What survives: same history, same moment, thickness to infinity first and time second, and a layer slower than the crowd's memory. Otherwise something other than endless shear must fix the size, without marking a direction in the plane (x, z).
   - *Weak and slow* are stated. Slow means slower than the crowd needs to *swing round*. For the u-layer it means slower than it needs to change its *strength*, a different and possibly longer time.
   - *A layer that arises by itself* is braked like an imposed one only if the crowd is fast against it. Not said.
   Ermesinde's report of today (push_shear_alone_derivation.md, findings 5, 6, 8) lists most of these for the twin statement on a streak across z, and finding 6 names nu_T + S nu_T' for slopes in y. The page cites neither. One thing is better here: v = 0, so there is no lift-up.
   *Does the turning put anything elsewhere?* No, to first order. <vv> and <uv> change only as W'^2. <uw> changes by (uu-ww) W'/S but doesn't vary along x or z, so it exerts no force. <uu> and <ww> change at second order if <uw> starts at zero. For a u-layer <vv> does change at first order, but mean pressure balances it along y. Nothing reaches the flat layers.
   *Direction for u.* d(tau)/dS > tau/S is the same sentence as "tau grows faster than S". It is right and has no content until the law tau(S) is known. In the flow the page names, endless with only S and nu, a settled state if there were one would give tau = constant x nu S by dimensions, so *equal* brakes. With a fixed outer size and tau ~ S^2 it would be twice nu_T. With stirring it could go either way. "The brake works against the record" is therefore conditional, and not shown for this box. lines.md does call it "a direction, no number".

8. [decides] As a demand on closures it has two meanings.
   - *The layer given as a mean slope:* every rule without a preferred direction and local in the slope meets it (requirements R2): mixing length, S-A, k-omega. A pass separates nothing; Ermesinde ruled the same. Pair equations meet it too if endless, settled and carried properly. Fair, but empty.
   - *The brake pairs put on their own wave (0,ky,0), for ky to 0:* this is what page and ledger line need, and it does not follow by construction. Turning the whole crowd also turns its internal kicks and brakes. The pair kernel for one wave holds the layer's shear acting on the crowd with the crowd's own kicks and brakes *unturned*. The two agree if those parts have no direction, which here they have. Toy without pressure, steady R with fixed kick D and brake B: round D and B give 1.000 against nu_T = 1.000. D with a uv part gives 1.000 against 1.400. B unequal for u and w gives .595 against .833. Turning D and B as well restores 1.400 and .833. That shows the step isn't automatic; it isn't a computation of pairs, whose terms might still cancel.
   - Fairness: a test only under the conditions of 7, in an endless flow, never in the 3:2:1 box, where length and width differ and turning isn't a symmetry at any ky.
   lines.md doesn't claim pairs meet it. The ledger's "the exact brake nu_T ... as a test for closures" goes too far without the conditions and the meaning.

9. [limits] Choices. Owned: lag zero, phases summed before the ratio, thickest layer, one box, viscosity, net. Not owned: the plain quotient as measure; lines .33/.67 placed without regard to the floor; "round" taken as the neutral case; the result still read after the ruler's check failed. No fitted number found, and nothing looks chosen for the result. ky = .5 is the longest wave of the box, as tall as the box itself, so "thick layer" means box-sized.

10. [minor] Between "before the sum" and the finished result lie 2 min 10 s in git. The order of commits is right. That nothing was computed before can't be shown.

11. [minor] "So whatever makes u-layers stronger ... is swirls on each other" follows from the judged balance and holds here. It is no prediction of an unseen quantity: the state ratios were known, and only K_u/K_w was new.

MAY BE SAID
- "In this box independent partners, at one moment, kick the thickest u-layer 4.7 +- .1 times as hard as the w-layer, where the flow has 12.5 +- .8. Partners made round give 2.3."
- "By the lines: the number (.38 +- .03, a quotient; .08 would be a kick without preference, .18 is the round control)."
- "In pairs' state a factor 1.8 is left, which by pairs' own equations lies in how long kicks last and how hard each layer is braked. In the true flow a factor 2.7 is left, and partners that depend on each other may be in it too."
- "If a crowd has one settled, mirror-symmetric state for each shear, whatever its direction, a weak, slow w-layer much thicker than the swirls is braked by nu_T (plus viscosity), and a u-layer by the slope of the stress against S. Not known to apply to endless shear; doesn't apply to this box."

MAY NOT BE SAID
- "The kick holds .38 (.60, .88, 1.09) of it" as a share; that c near 1 at ky 1.5 or 2 shows the kick explains thinner layers.
- "The rest lies in time" of the true flow.
- "Exactly nu_T" in endless shear without the conditions; that u-layers *are* braked harder; that the brake *does* work against the record in this box.
- That the demand separates closures; that pairs meet it, or fail it, by construction.
- Anything about layers in general, walls, other boxes, nets or viscosities.

NOT CHECKED: the runs behind the two records (start, window, stirring setting of pairs, time step); net or box dependence; how long kicks last or the brakes in either flow; what dependent partners add; pairs' brake for ky to 0 computed from its real kernel; that endless shear has no settled state (taken from the project's pages and general knowledge); the independent-kick number .4 for the roll. One command's output was too long and the system saved a copy outside my folder; I didn't open it. Nothing in the checkout was changed. I keep my folder because this report is in it.

Ledger: change Ada-0101-21. outcome: held in part. judged: with limits (Theodwyn). why: shown by two hands: independent partners at one moment kick u over w by 4.69, 2.39, 1.73, 1.47 at ky .5 to 2, flow 12.5, 3.95, 1.98, 1.35; round partners 2.28 at .5; a kick without preference would read c = .08, .25, .51, .74, so c is a quotient, no share. happened: a factor 2.7 is left in the true flow, 1.8 in pairs. taught: in pairs the rest is lasting kicks or brake by construction; in the true flow dependent partners may be in it too. Check what "no effect" reads before drawing lines. open: lasting kicks, brake and dependent partners, unseparated; whether pairs' own brake on a w-layer tends to nu_T (not given by symmetry: kernel leaves internal kicks and brakes unturned); the brake statement needs one settled state for each shear, not known in endless shear. Related: Ada-0101-13, Ada-0101-20.
