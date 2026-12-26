# Are a swirl's partners strangers, in a fluid? Plan for sign twins in a small stirred box (Theodora, 2026-12-26; not judged, nothing stepped)
**Runs:** the exact equations on the waves of two small stirred boxes, once with true signs and once with random signs on whole trios; then the same pair in weak shear.
**How long:** about 40 minutes on 4 cores (2.5 core hours, a threefold margin included); it stops itself if the trial says over 3 hours. It needs a new compiled program.
**Decides:** whether signs that no squares-only equation can see move the settled energy hand-down, or the momentum transport, by more than a few per cent.
**It can say "they matter" for swirls of like size. It can't say "strangers are safe in every fluid":** no small box can. Walls and long carriers stay open.
**Goes to a judge; runs only with the owner's yes.**

## 1. Which signs to flip
Equation, waves k + p + q = 0, sign e(k,p,q) = +1 or -1, the same for a trio and its mirror (-k,-p,-q):

    du_k/dt = linear motion + stirring + P_k (-i) sum_{p+q=k} e(k,p,q) (k.u_q) u_p

- **The field stays real and divergence-free** for any such e: mirrors share the sign, and P_k acts after the sum. Each trio keeps its own energy, so energy holds trio by trio. A uniform speed still changes nothing: its phases cancel in every trio.
- **Whole trios, not single spins.** Flipping one helical part is allowed (real, divergence-free, energy kept). But where averages mix the two spins, as in shear, a pair equation holds products of two *different* spin parts of the same three waves. It would see that flip. With the whole trio flipped it only sees e times e = 1.
- **Not Ansgar's block flip ("all like-sized trios").** A ring has four trios, and its sign is their product. Four flips give +1. Counted: that flip changes **none** of the rings made of like-sized trios only. It would have reported "strangers" for the wrong reason.
- **Not one flip:** one trio among 1456 can't show. **Random signs** turn half the rings, so the rings' joint effect averages out. From memory (Kraichnan), with very many waves such a twin really is a world of strangers.
- **Renamings** u_k -> -u_k turn all trios on that wave and change nothing. Counted: 1456 trios have 112 independent renamings, so 2^1344 different sign classes. A random draw is never a renaming in practice.
- **Carrying.** A long wave K moves p to p+K. Its effect on a trio cancels only if the trios before and after have the same sign. Plain random signs break that. So **guarded signs:** in every ring where one wave is at most 0.71 times as long as each other wave (|k| ratio, squared 0.5), the trios holding it stay +, and the other two share a sign. Counted: no such ring changes, and 45% and 44% of all rings still do.
- **In shear** waves move, but k + p + q = 0 holds for the whole life of a trio, so its sign is well defined. It must stick to the *moving* trio: at put-back the label (a,b,c) becomes (a,b-a,c). A sign tied to the box label would jump there, and a pair equation with memory would see it. So: sign = fixed random function of the three birth labels (a, b + a n, c), n the number of put-backs so far.

## 2. The boxes
**Units:** shortest wave number k0 = 1, stirring power 1. Viscosity 1/Re. Cube, no walls.
**Nets:** all waves with k0 <= |k| <= 2 k0. No wave is less than half as long as another, so no slow long carrier exists.

| | waves | trios | rings on each trio |
|---|---|---|---|
| Net 1, labels with 4 <= l² <= 16 | 230 | 1456 | 32 |
| Net 2, labels with 6 <= l² <= 24 | 428 | 4854 | 55 |
| Side net (long waves too), 1 <= l² <= 16 | 256 | 2516 | 82 |

**Box A, no mean flow.** White-in-time, round, divergence-free random stirring of the waves up to 1.25 k0. Its average power is then the same in both twins by construction.
**Box B, shear.** The same stirring, U = S y with S = 0.25, Re = 8, put-back every S t = 1, tilt from -1/2 to +1/2, entering waves at zero. Plain signs by birth label.
**Deaths:** the earlier box had no source, so a draw could die for good. Here stirring never stops, so no draw can. **No draw is dropped or chosen by its outcome.**
**Put-back:** 65% of waves and about a third of trios survive each one, so a trio lives about 6 time units. In B the energy lost at put-back must be under a quarter of all loss in both twins, else B gives no mark. Box A has no put-back at all, which is why it comes first.

## 3. Runs, readings and marks
| Run | Net | Re | Signs | Draws |
|---|---|---|---|---|
| A true | 1, 2 | 4, 8, 16 | true | 128 |
| A twin | 1, 2 | 4, 8, 16 | guarded, 16 sign draws | 16 each |
| A plain | 1, 2 | 8 | plain random, 16 sign draws | 16 each |
| A side | side net | 8 | true; guarded (at most half as long: 28% of rings change) | 128; 256 |
| A renamed | 1 | 8 | random renaming, 16 sign draws | 16 each |
| B true, B twin | 1, 2 | 8 | true; plain by birth label, 32 sign draws | 512 each |

A: time 0 to 20 thrown away, 20 to 120 averaged. B: 20 thrown away, 200 averaged. Runge-Kutta, fourth order, step 0.04. Fixed seeds; no draws added later.

**Read in A.** h = viscous loss in the *unstirred* waves. D = ln(h twin / h true), h averaged over draws and signs.
h is a blunt reading, so D is turned into **X = D / (d ln h / d ln c)**: the change of all couplings by a factor c that would move h as much. No extra run is needed: factor c at fixed viscosity is Re -> c^(2/3) Re, so d ln h/d ln c = (2/3) d ln h/d ln Re, from a parabola through the three true runs.
**Read in B.** Y = ln(-uv twin / -uv true).

**A strength counts** if h true is between 0.2 and 0.9 of its equal-energy value (loss share 0.88 on net 1, 0.92 on net 2) and d ln h/d ln c is at least 0.25. Below, nothing is handed down; above, the cut net fills up evenly and any signs give the same. Decided on the true runs alone. Fewer than two that count on either net: A gives no mark.

| Word | A | B |
|---|---|---|
| **They matter** | whole interval of X beyond 0.10, same side, both nets, at two neighbouring strengths | whole interval of Y beyond 0.10, same side, both nets |
| **Small here** | whole interval of X inside +-0.05, both nets, all strengths that count | whole interval of Y inside +-0.10, both nets |
| **No decision** | all else, or the two nets' X differ by more than 0.05 where both should mark | all else |

"They matter" needs A **or** B. "Small here" needs A **and** B. If one says matter and the other small, both are told, no joint word.
**Why these lines.** A squares-only equation gives one answer for both twins, so it misses one by at least half. 0.10 leaves 5% that can't be mended, more than "a few"; 0.05 leaves 2.5%. X is in units of coupling because a factor c there changes the wall slope constant by 1/c (judged). B gets the wider line since -uv is noisier. The six-swirl card used 0.20 for "matter"; 0.10 is my choice, made after seeing its result (median 0.037), before any fluid number.
**Error:** 95% intervals by resampling sign draws, then whole draws in them (true: whole draws), 2000 times. Expected, from guesses: +-0.015 in X, +-0.04 in Y. If wider, the word is "no decision", never more draws.

**Checks before production** (print pass or fail): energy trio by trio 1e-12; divergence and mirrors 1e-12; true signs against the committed right-hand side (`ideas/v2_small_box_program.py.txt`) 1e-12; sum of squared couplings, and form 1c's pair exchange, identical in both twins; linear motion against the closed solution 1e-6; carrier rings changed: 0; sign of a trio unchanged over a put-back; renamed twin with renamed start and noise the same to 1e-8 up to time 2; resume bit for bit.
**Checks in production:** renamed twin's X interval holds 0 and lies inside +-0.05 (else no mark in A); step halved for Re 8 and 16 on net 1, 64 draws with true and 64 with guarded signs: X moves by less than 0.02 or its 99% interval holds 0; energy budget 1%.

## 4. What else could fake an answer
Predictions are rough guesses. Judged sizes of rings over squares (0.04 to 0.68) are for a random start, not a settled flow.

| Explanation | X guarded | X plain | Net 1 to net 2 | Y |
|---|---|---|---|---|
| Strangers: rings cancel | 0 +- 0.02 | the same | stays 0 | 0 +- 0.03 |
| Rings add up | 0.02 to 0.15 in size, twin probably hands down less | about the same | stays | similar size |
| Broken carrying, not rings of like size | near 0 | clearly larger | stays | larger |
| Few waves: chance of single rings | large scatter between sign draws | the same | shrinks | shrinks |
| Net fills up evenly | 0, but the strength doesn't count | 0 | 0 | small |
| Put-back cuts memory | not present | not present | - | pushed to 0 |
| Twin has another strength of turbulence | power equal by construction; the change of h *is* the effect | | | part of Y, can't be split off |

- **Guarded against plain** separates carrying from like-sized rings. If they differ by more than 0.05 at Re 8, a "matter" from B alone doesn't count, because B uses plain signs.
- If X halves or more from net 1 to net 2, the "matter" word falls: the effect may vanish with more waves.
- The side net shows whether longer waves drown the effect. It changes fewer rings, so it gets **no mark**.

## 5. What each outcome changes
| Outcome | In our work | May not be claimed |
|---|---|---|
| **They matter** | No new squares-only form, cap or memory is offered as *derived*. 1c keeps its status. What is carried must know something of rings | that 1c is refuted or this explains its miss; that a squares-only equation can't be near by luck; a size for real flows or walls |
| **Small here** | Signs are no reason to stop squares-only forms; memory and cost are the open points. Ring work rests | that strangers are proved; that any form is right; anything on walls or long carriers |
| **No decision** | Nothing. No second box of this kind; the question goes back to paper | that it was "nearly" either |

Allowed after "matter": "In two stirred boxes of like-sized waves, changing trio signs that no squares-only equation can see moves the settled [hand-down or -uv] by [X or Y]; such an equation must miss one twin by at least half of it."

## 6. Computing time
- **Earlier program:** 17 minutes on 4 processes for 15.4 million evaluations, so about 0.27 ms each. It uses a grid product, which **can't carry a sign for each trio**.
- **New:** sum over trios in C. Timed on random numbers, nothing stepped: 0.015 ms (net 1), 0.057 ms (net 2) for one draw and one evaluation; the side net by proportion 0.03.
- **Need:** A about 17 million evaluations on each net, B 22.5 million, side net 4.6, checks about 3. Bare 0.85 core hours; times 3 for the rest of the step: 2.5 core hours, **about 40 minutes on 4 cores**. The old program's cost for each evaluation would already give over 1.4 hours.
- 4 draws of each kind are timed first; over 3 hours it stops and reports. Progress saved every 10 minutes, resume shown first.

## 7. Sealing
- The earlier exact records stay closed. This is another flow (stirred), not a rerun of that one.
- **Printed:** X, Y, their intervals, "counts" yes or no, scatter between sign draws, checks, time. **Never formed or printed:** k, b, -uv/k. **Never printed:** h, -uv, d ln h/d ln c. Records sealed like the earlier ones, hashes in the log.
- **Does it show something the sealed shear run should show first? No, as I read it:** that run is steady shear without stirring; here only ratios between twins appear. The judge should confirm it for box B.
- Nothing here sets a number in any equation. X is not a correction factor.

## 8. What stays open
- **Long, slow carriers together with fine like-sized swirls** need far more waves. **Walls:** pair averages there link two heights; whether a flip stays hidden must be shown first.
- One shear, one strength in B. Stirring at the largest scale may itself keep rings short.
- **Seen:** the listed files, the six-swirl result, the small-box ratios and deaths. **Computed:** counts and one timing (`counts.py`, `more.py`, `safe2.py`, `t.c`, logs beside them). `safe.py` and the last line of `more.log` are wrong (carriers' own trios weren't held fixed); `safe2.log` replaces them. No flow was stepped.
- **Not checked:** noise guesses; whether Re 4 to 16 counts; 1c's blindness line by line (a check above); guarded signs in shear; the Kraichnan statement at its source.

# In force on top of the plan: the judge's conditions, word for word (2026-12-26)
Ruling: FROZEN WITH CONDITIONS ([gate](../../../judge/twin_box_plan_gate.md)). Where W1 to W9 and the text above differ, W1 to W9 hold. **Not run: waits for the owner's yes.**

**W1** (replaces "No extra run is needed ... three true runs."): "The slope d ln h/d ln c is measured: at each Re and net two more runs with true signs and every coupling multiplied by 0.8 and by 1.25, 128 draws each; slope = ln(h at 1.25 / h at 0.8) / ln(1.25/0.8). These runs are resampled with the others, so the slope's error is in X."
**W2** (added after "Read in B"): "B's sensitivity Z = d ln(-uv)/d ln c is measured in the same way, 256 draws for each factor and net. B says 'small here' only if the 95% interval of Z lies wholly beyond 0.25 in size, same side, on both nets; otherwise B can say 'they matter' or 'no decision' only. B gives no mark if the 95% interval of -uv, in either twin on either net, isn't wholly above 0."
**W3** (replaces "'They matter' needs A **or** B ... no joint word." and the sentences on guarded against plain and on X halving in section 4): "A strength counts only if it counts on both nets. A's 'they matter' needs the same two neighbouring strengths on both nets, neighbours being 4 and 8, or 8 and 16. If at a strength that would carry A's word the two nets' X, as values, differ by more than 0.05, A says 'no decision'. The joint word 'they matter' needs A to say it and B not to say 'small'. 'Small here' needs both. If B alone says 'they matter', this is reported as 'the momentum moves under plain signs, which break carrying too', without a joint word. All else: no decision. Guarded against plain is reported without a mark."
**W4** (added to "Error"): "The interval used is the wider of the resampled one and the t interval over sign-draw means (15 degrees of freedom in A, 31 in B), the error of the true runs added in squares."
**W5** (replaces the renamed and step checks in production): "Renamed twin: X's 99% interval holds 0 and lies inside +-0.05, else no mark in A. Step halved, Re 8 and 16 on net 1, 64 draws with true and 64 with guarded signs: the 99% interval of the change of X lies inside +-0.05, else no mark in A at that strength on either net. Step halved in B on net 1, 128 draws with true and 128 with plain signs: the 99% interval of the change of Y lies inside +-0.10, else no mark in B. A failed check is reported; nothing is rerun with other steps, seeds or draws."
**W6** (added to section 2): "All runs start from zero velocity. Noise enters as a Gaussian kick after each full step, perpendicular to the wave's present direction, equal average energy for every stirred wave, 1 per unit time in all, mirrors counted. In B the stirred waves are those whose present label has l² <= 1.5625 times the net's smallest l². -uv is summed over all waves and averaged over all steps of the window, not only at put-back. '512 each' is 512 draws for each run, 16 for each sign draw. Seeds: sign draws 1 to 16 (A) and 1 to 32 (B), the same at every strength; noise seeds are numbered by run and draw in the program, and no two runs share one."
**W7** (replaces "Allowed after 'matter'", and rows 1 and 2 of section 5 where they differ):
"*Allowed after 'matter':* 'In two stirred boxes of like-sized waves, giving whole trios random signs, which no squares-only equation can see, changes the settled hand-down as much as changing all couplings by a factor exp(X) would. An equation that sees only squares gives both flows one answer and so misses at least one of them by at least half the difference.'
*In our work after 'matter':* a new squares-only form is offered as derived only if its derivation shows where it uses the fluid's own signs (carrying, the renaming rule, or another exact law). 1c keeps its status.
*May not be claimed after 'matter':* that squares-only forms can't be derived or are wrong for the true signs; that rings, rather than carrying by swirls of nearly like size, are the cause; that 1c is refuted or its miss explained; a size for real flows, walls or a long range of sizes.
*In our work after 'small':* signs of like-sized trios aren't used as a reason against squares-only forms; ring work rests until somebody brings a new reason.
*May not be claimed after 'small':* that strangers are proved; that squares-only forms are right or accurate; anything on walls, long carriers or a long range of sizes.
*Always said:* 0.10 was chosen after the six-swirl result and isn't that card's 0.20. In B waves get as short as 0.84 k0 and as long as 2.45 k0 in wave number, so some are less than half as long as others. Agreement of the two nets tests the number of waves only."
**W8** (replaces the "Printed" point of section 7): "**Printed:** X, Y, their intervals, scatter between sign draws, 'counts', 'Z large enough' and 'put-back loss under a quarter' as yes or no, checks as pass, fail or relative residuals, time. **Never printed or written in the open:** total energy, any stress, h, D, any loss or work, Z, or the slopes. Total energy is formed only inside the budget check and is never combined with -uv. In B no single stress but -uv is formed. All records, progress files and the trial's output are sealed, mode 0600, outside every checkout, never pushed, their hashes in the log, until the sealed shear run's first reading is committed or its plan formally closed. No form is run on box B and set beside Y before then."
**W9** (added to section 6): "With W1, W2 and W5 the need is about 4 core hours, about 1 hour on 4 cores. The limit of 3 hours stands. Before production the program, its checks with their log, the seeds and `t.c` are committed, their hashes fixed, and a judge reads them against this plan. No production run starts without that reading and the owner's yes, which must name this as an exception to 'no new simulation before the equation stands on paper'."
