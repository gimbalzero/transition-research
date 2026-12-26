# Theory book: the blackboard

**What this is.** The one place that says what we believe about the version 2 equation, why, and what we are trying next. Written for somebody who arrives months from now and knows nothing of our talks.
- **This page is the blackboard:** only what holds today. It is rewritten when that changes, and stays under about 150 lines.
- **[lab_book.md](lab_book.md) is the lab book:** dated entries with the reasoning, the equations, what broke and what it taught. Entries are only added. A mistake is corrected by a new entry that names the old one.

**Labels.** `JUDGED` a judge allowed this wording. `TESTED` somebody other than the author tested it, no judge yet. `HINT` the author's own word, or the coordinator's thinking. Nothing moves up a label by being repeated.
**No scores here.** Whoever builds a rule reads this page, so benchmark scores, sealed data and the final-check flow never appear. Paths are given from `reports/turbmom_ops/`; many of these files are still only on the coordinator's branch.

Last rewritten: 2026-12-25.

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
| The mean flow sits at the edge of stability | the neutral mean is nearly laminar, or far off; measured means are stable (D78, D83) | closed line |

**Closed means these roads, not the physical ideas behind them.** Reopen one by breaking the condition in the middle column.

## 4. The equation we have, and why it is set aside
**Form 1c** (`judge/exact_motion_form_1c_derivation.md`): N from pairs of swirls that meet, move by exact linear motion, and are forgotten through pressure; a cap keeps averages possible. No fitted number.
- Without mean flow and in round, steady turbulence it is Kaneda's published theory: box constant 1.72, skewness 0.61.
- In weak shear it hands over too little momentum (0.245, asked 0.44 to 0.76).
- In two coarse small boxes its momentum transport was 2.49 and 1.99 times the exact one on the same waves. By the line fixed before: between, neither passed nor stopped (`judge/small_box_run_audit.md`).
- One wall solve would take 5 to 25 days as the program stands. Mirror symmetry and a better program should bring that to 6 to 82 core hours at Re_tau 180, middle 21, growing about as Re_tau (TESTED parts, counted total, no solve timed: `ideas/round_4/test/thorvald/report.md`). The mark for that growth is 2.4, so it is still too dear for the benchmark. **Not refuted; no more patches on it.**

## 5. What we think now (HINT, the coordinator's reasoning)
1. *What is lost in pair averages* seems to be how trios hang together. Pair theories hold each coupling squared, so its sign is gone. Best evidence: two sets of given stirrers with the same averages gave 5.19 and 2.26 for the same quantity (`pieces.md`, screen-grade). No closure on those averages can meet both.
2. *A lasting state needs three things at once:* a source for the largest swirls, a drain paid by name, and something that answers a swirl's own strength, or lets swirls share energy. This is wider than what the judge allowed, which binds linear growth on independent shears only.
3. *Roads still open:*
   - **(a) Rings, computed.** They aren't small: for swirls of like size, in made-up round fields, rings oppose a trio's own losses and exceed them (JUDGED, `judge/round_4_rings_derivation.md`). They would have to be computed, not deduced.
   - **(b) Swirls that eat their own shear.** One more variable, the strength of a patch. Osric's hope (`ideas/round_4/osric/card.md`): a swirl flattens its own shear, and that sets its strength. In the form with sheets nothing comes from outside: eaten sheets refill by viscosity. Tested by Wilhelmina (`ideas/round_4/test/wilhelmina/report.md`): **no decision, parked.** Swirls live on a stable mean once a patch loses 1.2 to 1.6 times the mean shear, more than the line fixed before allowed, though perhaps not more than a real burst takes. Open: can a swirl take while weak and pay while strong, enough to live? And are sheets the right shape at all?
   - **(c) The largest motion exactly, the rest by averages.** Published relatives follow it in time and give a wall slope constant of 0.71 to 0.77, far from the measured value.
4. *Leaning:* open. (a) was the lean until its shortcut fell. Whatever comes next has to say how long swirls remember each other, since that is the unknown no identity has supplied.

5. *Outside view (Ansgar, `ideas/round_4/ansgar/card.md`):* a short equation, nothing fitted, right to a few per cent on every flow, is unlikely but not excluded. The reason: if shear is left out of the memory, kappa = kappa_1/theta, so 1% in the memory is 1% in the slope, and swirls of like size offer nothing small to control that error.

## 6. Next step
**Are a swirl's partners strangers?** Two motions share everything a pair equation sees and differ only in the signs of whole trios. On 40 made-up nets of six swirls they settled mostly within a few per cent of each other (median 3.7%, largest 34%). By the lines fixed before: **no decision** (TESTED, `ideas/round_4/test/isidora/report.md`). Six swirls hold one ring; a fluid holds very many, which may cancel or add.
1. *The same question in a fluid* needs a small-box simulation: the exact equations beside their twin with the signs of like-sized trios flipped. The plan is judged and frozen with conditions (`ideas/round_4/twin_box/plan.md`); it waits for the owner's yes. Even "they matter" wouldn't rule pair equations out: true signs obey exact laws that random ones don't.
2. *Cost.* The cap is cheap enough and heights can be compressed. What costs now is the sum over partner swirls, and nobody knows how many rounds a steady solve needs. A cheaper sum comes before any wall solve, but only once a form has the physics right: cost is no reason to choose one.
