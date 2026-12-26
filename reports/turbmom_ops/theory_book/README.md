# Theory book: the blackboard

**What this is.** The one place that says what we believe about the version 2 equation, why, and what we are trying next. Written for somebody who arrives months from now and knows nothing of our talks.
- **This page is the blackboard:** only what holds today. It is rewritten when that changes, and stays under about 150 lines.
- **[lab_book.md](lab_book.md) is the lab book:** dated entries with the reasoning, the equations, what broke and what it taught. Entries are only added. A mistake is corrected by a new entry that names the old one.

**Labels.** `JUDGED` a judge allowed this wording. `TESTED` somebody other than the author tested it, no judge yet. `HINT` the author's own word, or the coordinator's thinking. Nothing moves up a label by being repeated.
**No scores here.** Whoever builds a rule reads this page, so benchmark scores, sealed data and the final-check flow never appear. Paths are given from `reports/turbmom_ops/`; many of these files are still only on the coordinator's branch.

Last rewritten: 2026-12-26.

## 1. The problem in four lines
Flow between plane walls, U(y) the mean, u the swirls, R(y,y') = <u u^H> the pair average for each wave along the wall:

    mean:     0 = G + nu U'' - d<uv>/dy                                   exact
    swirls:   dR/dt = L[U] R + R L[U]^H + N                               exact; L holds shear, rotation, viscosity, pressure, no slip
    N = swirls acting on swirls = averages of three swirls                <- the unknown

Everything hard is in N. If N is dropped, swirls die on every mean flow whose L is stable. If it is guessed, a number comes in. The goal is an N that follows from the equations, with the one physical assumption said in words.

**Words.** *Trio:* three swirls whose waves close a triangle; all exchange goes through trios. *Memory:* how long three swirls stay in step before they forget each other. *Ring:* trios that share swirls so that a push comes back to where it started. *Cap:* the least change that keeps averages possible.

## 2. What any answer must do
| Demand | Label |
|---|---|
| Swirls acting on swirls create no energy in total; averages stay possible (never negative) | JUDGED |
| A uniform speed changes nothing. A very large slow swirl acts on a small one almost like a uniform speed, so its effect must fade with size | exact demand; the test line for it is ours (`ideas/round_4/marks.md`) |
| Rotation has to appear somewhere in the equation, or the law keeps its non-rotating solution | JUDGED |
| Near a smooth wall -<uv> falls as y³ at leading order | JUDGED |
| Motion that doesn't vary along the stream can't keep itself alive (no rotation, no curvature) | JUDGED |
| Multiply swirl-on-swirl by c in the swirl equation: the wall slope constant must become kappa/c (if the log slope doesn't depend on the viscous and outer layers). This catches sizes put in by hand and little else | JUDGED |
| It can be solved: at most 30 core hours for a channel at Re_tau 180, 2.4 if the cost grows as the speed. This line has stopped more forms than physics has | our line (`ideas/round_4/marks.md`) |
| It must say in words why the turbulent state is the one that lasts; exact averages can't, because laminar flow obeys them too | JUDGED |

Exact wordings: `judge/round_4_proofs_derivation.md`, `judge/round_4_exclusions_derivation.md` and `exact_demands_draft.md` (a draft, not judged as a collection).

## 3. Roads that are closed, and by what
| Road | What closes it | Label |
|---|---|---|
| Deriving the slope from conservation, symmetry, no slip and linear response alone | a family of motions keeps them all and has slope kappa/c for any c. The family breaks slow carrying, so an argument that uses slow carrying isn't hit | JUDGED |
| Choosing turbulence by adding more steady averaged identities | laminar flow and mixtures satisfy every one of them | JUDGED |
| Getting the ring sum, or a number, from the renaming rule (Kelvin's theorem) by itself | at the order where rings first enter, from a Gaussian start in a round field, the rule doesn't reduce rings to squares, and it supplies no lifetime. Open: the whole series, settled spectra, walls, the rule together with the dynamics | JUDGED |
| Following real motion in time through the whole depth | cost grows at least about as the square of the speed | TESTED |
| Small swirls as steady patterns that repeat in a plan **and vary in all three directions**, in a uniform gradient G | (G p).grad u = 0: only simple shear allows them; larger swirls also stretch. Waves on a real mean U(y) are untouched, and so are patterns uniform in one direction | JUDGED |
| Swirls that grow linearly on shears set by averages, with no source | growth of <E^q> is convex in q: level average energy means single swirls die. Holds for independent shears and swirls that share nothing | JUDGED; the mathematics is textbook |
| Proving that pair averages can't work for steady wall flow because "R and U don't hold enough", or by two fluids that differ in signs on whole trios | steady R and U already fix N; signs that keep the renaming rule are only a renaming of waves. Says nothing on written-out forms, for or against; nets cut to few waves aren't covered (`judge/no_go_pair_averages_derivation.md`) | JUDGED, with limits |
| Closing a population of bursts by the accounts of the mean flow and of one column alone | neighbours do reload each other's shear, but at any rate; the shear account is only the mean momentum equation differentiated. A law for the next burst is needed on top; whether the swirls' own equations fix it is open (`judge/neighbouring_bursts_derivation.md`) | JUDGED, with limits |
| "Strong shear shortens the memory" as the cure for weak shear | on a round state a rate that is one number per size can't change at first order in a gradient without trace. Holds in the limit of weak shear only (`judge/memory_under_shear_derivation.md`) | JUDGED, with limits |
| The mean flow sits at the edge of stability | the neutral mean is nearly laminar, or far off; measured means are stable (D78, D83) | closed line |

**Closed means these roads, not the physical ideas behind them.** Reopen one by breaking the condition in the middle column.

## 4. The equation we have, and why it is set aside
**Form 1c** (`judge/exact_motion_form_1c_derivation.md`): N from pairs of swirls that meet, move by exact linear motion, and are forgotten through pressure; a cap keeps averages possible. No fitted number.
- Without mean flow and in round, steady turbulence it is Kaneda's published theory: box constant 1.72, skewness 0.61.
- In weak shear it hands over too little momentum: 0.243 with the stirring kept, 0.385 with it stopped, asked 0.44 to 0.76 (one simulation, near its stirring, at S t = 2; without cap). By the lines fixed before, "no decision", since only one setting lies beyond the kill number.
  Its *settled* answer without cap has no constant for small swirls: lopsidedness handed down from large swirls fades more slowly with size than the part the shear makes, so the number drifts with the distance from the stirring. That neither explains nor excuses the miss (JUDGED, screen-grade numbers, `judge/memory_under_shear_derivation.md`). Quote such a constant of any closure only with that distance.
- In two coarse small boxes its momentum transport was 2.49 and 1.99 times the exact one on the same waves. By the line fixed before: between, neither passed nor stopped (`judge/small_box_run_audit.md`).
- **Its memory starts right and jumps wrongly** (JUDGED, with limits, `judge/lopsided_memory_derivation.md`). At age zero the first loss of one swirl's response is exact and comes from pair averages, with one factor for round and lopsided parts; 1c without cap starts so. But add swirls suddenly and its old trios lose faster at once, which exact motion doesn't do, because the present average stands for the stirrers' whole past. Silent in a steady state; a caution for anything it does while a flow changes quickly.
- **Its memory needn't fade** (JUDGED, with limits, `judge/memory_under_the_cap_derivation.md`). The cap can keep alive a motion that would fade without it; a made-up stirred, sheared box solves the equation and holds one wave's memory at full size. Where forgetting plus viscosity beats the shear's feeding in energy, memory fades for sure. Between walls: open, and streaks are where to look. So the last age kept is part of any answer until 2 and 4 times that age agree, and a short window shows neither that memory fades nor that a steady state exists.
- One wall solve at Re_tau 180 is now counted at 0.6 to 15 core hours, middle 2.7 (26 December: a better sum over partners, TESTED by a second hand, and a renewal that holds only the memory, HINT; `push/fast-sum/report.md`). The same count gave middle 21 before. Cost grows as about Re_tau^1.4, where the mark asks 2.4 core hours for growth 1, so the benchmark's fast rows stay dear; Re_tau 5000 isn't reached. Two rounds were timed on 26 December: 0.09 core hours for the sum over partners, 0.26 to 0.36 for a renewal, so ten rounds would take about 4 (HINT, one hand). **No full solve has been done.** The count of rounds holds only without the cap. With it, on a stirred made-up case between walls with the mean flow held fixed, a steady state exists, attracts in real time, and is reached in 8 to 12 rounds, with the cap on from the start too (TESTED by a second hand's own programs; the states carry an age-step error of 0.7 to 3.3%, and the cap moves this state by only 1.2%; `push/fast-sum/cap/three_answers.md` on `claude/push-fast-sum`). Without stirring and with a mean flow that moves there is no answer yet. The same search without the cap (so not form 1c) nearly settles at Re_tau 150, with swirls and with averages that stay negative (-0.011 of the largest); with the cap it doesn't settle. So in that search the trouble shows only with the cap on. Whether the cap or the way of making rounds is at fault isn't known: on the made-up case it was the rounds (HINT, one run each, `push/bench/searches.md` on `claude/push-bench`).
  The first try between walls (small box, Re_tau 150, 26 December) didn't settle in 400 rounds and had negative averages at the end, made by the mixing of rounds or not: no answer about the form (branch `claude/push-bench`, `runs/A1.log`). **Not refuted; no more patches on it.**

## 5. What we think now (HINT, the coordinator's reasoning)
1. *What is lost in pair averages* seems to be how trios hang together. Pair theories hold each coupling squared, so its sign is gone. Best evidence: two sets of given stirrers with the same averages gave 5.19 and 2.26 for the same quantity (`pieces.md`, screen-grade). No closure on those averages can meet both.
2. *A lasting state needs three things at once:* a source for the largest swirls, a drain paid by name, and something that answers a swirl's own strength, or lets swirls share energy. This is wider than what the judge allowed, which binds linear growth on independent shears only.
3. *Roads still open:*
   - **(a) Rings, computed.** They aren't small: for swirls of like size, in made-up round fields, rings oppose a trio's own losses and exceed them (JUDGED, `judge/round_4_rings_derivation.md`). They would have to be computed, not deduced. First round, on nets of six swirls (TESTED, `push/rings/examiner/round_1.md`): carrying all four-swirl averages with viscosity as their only clock gets the sign of the rings right, but hands down 23 to 33% too little. The same with a clock of its own is off by 3 to 4% in the median, yet its speed is a chosen number, and followed in time its averages become impossible, so it falls on two lines. The number isn't derived; that nothing inside the equations could fix it isn't shown either (JUDGED, `judge/push_rings_derivation.md`; wording `push/rings/claims.md`, both on `claude/push-rings`). All are far too dear for a fluid.
   - **(b) Swirls that eat their own shear.** One more variable, the strength of a patch. A swirl does flatten its own shear, but no equation came of it (Osric, `ideas/round_4/osric/`; tested by Wilhelmina, `ideas/round_4/test/wilhelmina/report.md`: no decision). The author withdrew the form with sheets: streaks give nothing back there, so rolls are never made; the smallest repair is the published restricted model with one wave (slope constant 0.53). **The idea is parked, not dead.** It reopens if somebody derives how neighbouring bursts reload each other's shear, which is swirl on swirl again. Neighbours reload each other without viscosity (Horatio's team, `push/push-neighbours/report.md`), yet that gives no equation either: missing is what one burst leaves behind, which is like-sized swirls on each other again. Parked.
   - **(c) The largest motion exactly, the rest by averages.** Published relatives follow it in time and give a wall slope constant of 0.71 to 0.77, far from the measured value. Tried again on 26 December (Imogen's team, `push/large-exact/report.md`): no form survived, parked. A sharp finite size ratio in a memory rule is a choice, not a consequence (JUDGED, `judge/splits_derivation.md`). The missing step is a closed formula for what a wave of like size does to a trio; on one made-up trio such a wave strengthened it, so not even the sign can be assumed.
4. *Leaning:* open. (a) was the lean until its shortcut fell. Whatever comes next has to say how long swirls remember each other, since that is the unknown no identity has supplied.

5. *Outside view (Ansgar, `ideas/round_4/ansgar/card.md`):* a short equation, nothing fitted, right to a few per cent on every flow, is unlikely but not excluded. The reason: if shear is left out of the memory, kappa = kappa_1/theta, so 1% in the memory is 1% in the slope, and swirls of like size offer nothing small to control that error.

## 6. Next step
**Are a swirl's partners strangers?** Two motions share everything a pair equation sees and differ only in the signs of whole trios. On 40 made-up nets of six swirls they settled mostly within a few per cent of each other (median 4.0%, largest 34%). By the lines fixed before: **no decision** (TESTED twice: `ideas/round_4/test/isidora/report.md`, and all 40 again by long random runs, `ideas/round_4/test/osmund/report.md`). Quote single nets from the second table only: the linear program behind the first can call a wrong answer settled. Six swirls hold one ring; a fluid holds very many, which may cancel or add.
1. *The same question in a small box of the exact equations* was run once, as frozen, on 26 December: **no decision** (JUDGED, `judge/twin_box_result_audit.md`). Nothing about the physics may be taken from it, and no second box of this kind follows. The question goes back to paper.
2. *A form on one true flow, without solving it* (Odette's suggestion). In a steady channel the exact N is -(L R + R L^H). Put the true R and U into a form's N and compare, before paying for a wall solve. It can show a form wrong; it can't choose one, and a small miss doesn't show that the form's own solution is near (`push/exact-check/`).
3. *Two cheap checks for any closure with a memory along paths:* does its loss start as the equations demand, with one factor for round and lopsided? Does the loss of old trios jump after a sudden addition? After the start the first thing pairs may miss is a lopsided average of three swirls, unless the stirring is Gaussian. Write the law of the stirring beside every "same pair averages".
