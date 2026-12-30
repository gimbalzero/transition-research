JUDGE REPORT  mode=GATE  item=claims-first, pages 1 to 9  record read at cc5dbc8bb (main ref), f17d032f6 (kaneda-shear). Ragnfrid, 30 December 2026
VERDICT: NOT TESTABLE as written, all nine; one claim (pages 5 and 6, bare) becomes testable in the form given in section 5.
Reason: the most popular claim, "round gift and one loss", is struck out by the exact flow already on file; the others have a border, a trap, or leave the hard part unknown.

## 1. Same claim in other words
- **A. Gifts are round, loss is one number.** Page 2 claim 1 (gain and loss free for every wave), page 4 claim 1 and page 9 (one gain, one loss for each size). Page 6 joins it through its "one memory a size".
- **B. Gifts are round, nothing said on the loss.** Pages 5 and 6 without that memory. Weaker than A; A's death doesn't kill it.
- **C. Larger swirls are only a gradient.** Page 2 claim 2, page 7 claim 2, page 8 claim A. Page 1 claim 2 is its neighbour at the small end.
- **Alone:** D page 1 claim 1 (equals come too late); E page 3 (shear ends returns); F page 4 claim 2 (exchange has no memory of its own); G page 7 claim 1 (own offspring); H page 8 claim B (only neighbours in size count).

## 2. Findings that decide
**1. [decides A] It fails in the exact flow, at the wave that carries most stress.**
By hand: a wave with k1 = 0 isn't tilted and feels no pressure from the shear. Settled, stirred evenly, with T = gP - lR, everything unknown (g, l, viscosity, stirring, S) drops out and leaves, with t the direction across both k and the stream,
      2 R1t² = Rtt (R11 - Rtt).
I wrote this before opening any number for it. Left side over right side, wave (0,0,1), exact draws:
| Source | S = 1/3 | S = 1 | S = 2 |
|---|---|---|---|
| committed `push/kaneda-shear/programs/logs/streak.log`, two nets at S = 1/3 and 1 | 1.34, 1.46 | 1.56, 1.63 | 1.73 |
| my run on R5's flow (viscosity .10, net 17.5) | 1.34 | 1.64 | - |
Errors about .05 to .14 (committed log, taken as independent). A demands 1.
My run: the committed `draws.cpp` plus a direct read-out of T, so not an independent code. Energy and stress agree with the record's; the balances close within .0005 in T. Angle by which T misses the line through R:
| Wave, S = 1 | Share of uv | Net 17.5 | Half step | Net 26.5 |
|---|---|---|---|---|
| (0,0,1) | .64 | 17.9 +- .1 | 17.9 +- .2 | 18.4 +- .2 |
| (0,1,1) with its mirror | .18 | 16.0 +- .4 | 16.6 +- .7 | 17 to 19, +- 1.8 |
| (1,0,1), tilted, read at whole shear times | .10 | 16.4 +- .4 | 16.1 +- .8 | not read |
At S = 1/3 it is 9.8 +- .2 for (0,0,1) and about 22 +- 1 for (0,1,1).
- For the streak, uv is taken more slowly than the difference of the energies (.62 against 1.03 at S = 1 in the committed log). One loss can't be both. The part of T off the best line is half of the uv taken from that wave.
- "Gain never negative" fails too: at (1,-1,0) g is -.017 and -.019 (step, half step; no error bar worked out).
- Summed with sign the part off the line is 13% of the uv taken (39% without sign), far over the brief's 2%. So neither (a) nor (b) of section 4 is met.
- *Scope:* stirred, low speed, small box. It refutes A as a statement for every sheared flow. It doesn't show how A does at high speed or in a crowd of partners; whoever wants that needs a new claim with its limit named.

**2. [limits A] In print, A was already strained, and three pages didn't know it.** `ideas/v2_round_pieces.md` (24 December) is claim A for small swirls in weak shear. With one rate a size the two kinds of lopsidedness must stand as 11/3 = 3.67, whatever the rate. I re-derived this. Measured, as quoted there: 2.5, 2.65, 3.2; 1.9 stated errors off in each simulation. Strained, not excluded. Pages 4 and 9 miss this test; page 5 cites the page. Page 5's "nobody here has looked in an exact flow" holds for our own runs only.

**3. [limits A] Page 2's freer form says nothing in weak shear.** With g and l free for every wave, the two functions allowed by symmetry at first order in S are always met. For waves with k3 = 0 it says nothing at any shear (mirror symmetry: two numbers for two equations). A test over such waves passes by identity.

**4. [decides use of E] What it leaves out is nearly everything here.** Waves with k1 = 0 carry 86% of uv at S = 1 (both nets) and 76% at S = 1/3, in this small box. Page 3 leaves them out openly.

**5. [decides D] Dead by hand for the same waves.** Without exchange a wave with k1 = 0 goes on handing over momentum with no end of its own (lift-up; no tilt, no pressure). Its cross motion comes only from others or the stirring. So its equals end the handing over in the middle, not after it. For tilted waves the shear itself ends the handing over; the two runs then part "late" by linear motion alone, and the test passes for the wrong reason. The page's control (linear action off) doesn't catch that.

**6. [decides G] A form in disguise, no fact to test.** Strangers strained by the large swirl *are* its offspring from then on. After the swap, and in a flow of strangers, the exchange starts from zero by the same exact law. "Raised itself" and "strangers that have been strained" differ by no observable; the comparison clock is the thing in dispute. "Hardly" has no line.

**7. [decides H] Dead as worded, as its author says:** sizes close together are tied by viscosity, and naming a spacing is a number. Pressure reaches past neighbours.

**8. [limits C] True only for very unlike sizes; its test can't strike cleanly.**
- By hand, "stretching now" isn't enough: linear motion already depends on the past, and the main flow's past differs from a swirl's. So the first sorting must lean, claim true or false.
- Sorting by the past as well has no end short of a chosen length, and too few places.
- Sorting by a larger swirl that the small ones have changed makes a lean by itself (the page says so). At like sizes, where it matters, a failure can't be assigned.
- With a smooth filter part of the small ones' stress *is* a product of gradients by algebra: that part passes by identity.
- Page 7's stand-in box has a patch size, a cut and a restart as strangers in it; page 2's centre value has a window.

**9. [limits F] The cleanest look, but wide of its conclusion.** The shuffle has no border. But:
- "Before the energies change" compares two clocks; the half-way marks are numbers.
- It is probably false. On R5's flow the streak's return still falls from .240 to .139 between look-back 1 and 2 (`page.md` 3h, audited), while the exchange takes uv from the streak at about .36 a unit of time. A hint, not a kill: 3h reads one part only.
- If false, "every rule that reads the exchange off present pair averages is out at once" doesn't follow. In a settled flow the exchange follows from the pair averages by the balance. Out would be only its use while a flow changes.
- If true, the exchange as a function of all pair averages is still unknown, and the page has no way to it.

## 3. At weak exchange, and what stays unknown
| | At weak exchange | Where exact | Unknown afterwards; easier? |
|---|---|---|---|
| A | false: leaning parents give leaning gifts | no limit; "a crowd" is a hope | gain and loss, one balance; easier, but struck out |
| B | false, same reason | none named (page 6 says so) | gain a size, *and the whole loss with direction*, since A fails; half easier |
| C | right for unlike sizes only | size ratio without end | answer to a gradient history; like sizes left out; not easier |
| D | false, says so | none | births; a line stopped there before |
| E | returns are of higher order, so nothing is said | shear much faster than swirls, tilted waves only | everything with a streak or roll; the hard part |
| F | true if settled (viscosity rebuilds the exchange while energies stand) | there, where pairs do the job already | the exchange as a function of all pairs; not easier |
| G | not defined | none | a family's own averages, births; not easier |
| H | not looked at | none | one swirl's law given its neighbours; not easier |
Page 1 claim 2 (small ones never give back) is right at the far end of sizes, false in between, and removes what matters least.
No claim is killed by the uniform ride or by energy *as worded*. Page 3's random signs would harm a ride by slow long waves; its own exception must be built in, and then the test can speak only for the claim, as the page says.

## 4. Rank
| | Shortens, counting what stays | Killed cleanly |
|---|---|---|
| **1. B** (pages 5, 6) | middling | well, in the no-shear form of page 5 |
| **2. F** (page 4, claim 2) | little that is usable | well, if read as whole curves without half-way marks |
| 3. C | much if true, but only where it is easy | badly |
E, D, H, G below these; A is out.
**Worth testing: B, then F. I name no third.** C needs a way round finding 8 first. I expect both to fail. *If B passed it would still be no base for an equation:* it names no limit, and finding 1 leaves its loss open.

## 5. The test of B as I would let it through
**Claim tested:** what others hand a swirl has no lean. The exchange holds no S, so the question can be put without shear.
- **Flow.** Exact equations, no mean flow, so no tilting and nothing linear that makes lean. Stir only the waves up to one size, fresh at each step. Twins with the same noise: stirring with lean +a and with -a in the xy plane. Read half the difference, which is zero by symmetry for anything the net's shape does.
- **Quantity.** In every *unstirred* wave the half difference of R: its uv, its u1² - u2², its energy by direction, each over that wave's energy, beside the same in the stirred waves. No lean can arise there except by being handed on, so the loss needn't be known. Wave by wave, then by exact |k|: no bands.
- **Series.** At least three speeds, viscosity falling, each on a net shown good enough (next net and half step agree within the error). The claim lives on strong exchange, so lean must *vanish along the series*.
- **Controls.** (1) No exchange: unstirred waves empty. (2) Even stirring: half difference zero within error. (3) *Must fail the claim:* very weak stirring, where the gift's lean is known by hand from pairs; the program has to find that number. (4) A second amplitude of lean, half as large: the answer per lean the same, or it is reported as not linear. (5) The stirred size moved twofold.
- **Strikes it out:** at the highest speed the nearest unstirred waves lean by more than 2% of the stirred ones' lean (the brief's section 4), beyond three errors, and it isn't falling towards zero along the series. Error wanted: a third of that 2% or less, else "no decision".
- **Survives:** below 2% at the highest speed and falling. Anything else: "no decision".
- **No outcome may be used** for the size, speed or direction law of handed-down lean; for a gain, a loss or a memory; to prefer a closure; for walls or high speed. A pass isn't a pass in shear: it only allows the shear test, and page 5's flaw there (the shear still tilts) and page 6's (freedom from divergence) are unsolved. A failure strikes out "others hand on no lean"; it doesn't strike out that small swirls far down forget.
- **Tested by** nobody who wrote pages 2, 4, 5, 6 or 9. Lines committed first.

## 6. Limits of this report
- MAY be claimed: A is refuted on the stirred, low-speed flows named. MAY NOT: that lean is handed on (B), that A fails at high speed, or any use of the rates and angles above in a rule.
- My runs are screen-grade: one code, seeds 7 to 10, 6000, 1000, 800 and 4000 draws, times 15 to 40, 30 or 42. Programs beside this file: `patch.py` (makes `mine.cpp`), `ana.py`, `ang.py`, `chk.py`, `fin.py`, `shrink.py`. A first run on net 26.5 at step .05 gave not-a-number in at least one draw and was thrown away; the one quoted has step .04.
- *I broke a limit:* output files reached some 55 MB for several minutes, and 11 MB once more, over the 5 MB allowed. All are deleted.
- NOT CHECKED: the many-waves and twin-box numbers quoted on pages 1 and 3; the printed papers themselves; prior art for any claim (page 3 recalls stress handed from small to large swirls in Couette flow; that should be looked up before B is run); walls; `verify_logs.py` (the logs used have no verifier entry that I looked for).
