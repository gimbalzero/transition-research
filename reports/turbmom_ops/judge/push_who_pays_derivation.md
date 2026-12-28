JUDGE REPORT  mode=DERIVATION  item=`push/who-pays/page.md`, `programs/`  commit=6713a372  (Gerswind, 28 December 2026)

# VERDICT: hints only, nothing ready to freeze. Candidate 3 is UNSOUND as printed; the rest is SOUND WITH LIMITS or incomplete

| Part | Ruling |
|---|---|
| 1, exact part | SOUND WITH LIMITS; one sign wrong, one sentence too wide |
| 1A | SOUND WITH LIMITS; the end is proved |
| 1B | SOUND WITH LIMITS as algebra; the end is conditional; "acts only where the books are proved wrong" is false |
| 2A / 2B | end not shown / SOUND WITH LIMITS |
| 3A, 3B | **UNSOUND as printed**; 3C is only a sketch |
| 4A | SOUND WITH LIMITS as algebra, no derivation behind it; 4B is not a complete form |
| 5 | INCOMPLETE, rightly parked |

[H] by hand, [K] own program, [T] their logs. Nothing is fitted or taken from an experiment in any form. Every "late" form carries chosen ones.

## Section 1
1. **Identity: SOUND** [H; K 3000 cases, 2e-14]. B is built from the same h, so it tests nothing about the fluid. While h still changes, a growing motion of L - h needn't mean a growing memory.
2. **Sign wrong for a changing flow [decides for that line].** Printed: dR/dt = **-B** + (L-h)R + mirror. Right: **+B** [H; K: + misses 2e-14, - misses by order one]. 1A's proof needs +.
3. **"A held wave is always a fault in the books" is too wide [limits].** It holds for "for ever", in a settled flow that mixes. At finite age the page's own ink has negative births and no fault.
4. *Fixed places:* the square is exact. "No sign at any age" fails at birth, where C R^-1 C^H can only fall.
5. *Response formula and ceiling G J^-1 G^H <= Q: SOUND* [H; K, strongly non-Gaussian start, noisy fed triad: formula to .007, ceiling kept]. It needs a smooth law with finite J, not a settled flow. The *end* on paths also needs the flow as seen from the marked particle to mix; unsaid.
6. *Ink: SOUND* [K, written in labels: 1.06, 1.31, 1.70, then dead by age 40]. "Same energy by label as by place" is shown for ink, not for a swirl's old part.
7. *1(d): plausible, by hand only.* Its last sentence doesn't follow; see 1B.

## Candidate 1
8. **1A's end: SOUND** [H, K], also in changing flow, for all partners at once. Unsaid: R stays bounded, and lowest(hq) summed over time must diverge. Final decay needn't meet that.
9. **1B's end: conditional [limits].** With h settled every growth is <= -min q [K]. But h settles only if partners' legs die, which is what is to be shown.
10. **What the rule does [decides].** Where it acts, 1B's late rate is exactly -q_i: *the floor itself*. Births only decide *whether* it acts.
11. **It acts widely [decides].** It acts wherever births are below the floor, positive births included. On the page's own nets at age 24 [K, their tables, my march, two steps alike]:

| | motions | growing | acted on by 1B |
|---|---|---|---|
| N1, 3, .002 | 24 | 1 | **18** |
| N2, 3, .002 | 30 | 1 | **23** |

   So "only in motions that truly grow, or nearly" and "only where the books are proved wrong" fall. With h near hq, feeding above viscosity alone is enough [H].
12. **Printed form and program differ [decides for the tables].** Page: dD/da = -hq D, and viscosity in the floor's partners. `net1`, `net2`, `floor`: **-½ hq D**, and no viscosity there. Effect on the exchange 3% and 2%; floor halved/doubled in the printed form **14/14% (N1), 9/11% (N2)** [K; their 12/12 and 8/9 come back within a point].
13. **Choices, all free:** floor; its placing R^½ hq R^½ (1c's own loss would be hq R + R hq); clock (energy or amplitude, a factor 2; any function from 0 to 1); measure; one number per wave. "Late needs no number" means only "no *fitted* number".
14. *Hold* [H; `order.py` replays]: first slope; second order at fixed age and fixed R > 0, not uniformly; S t³ from a round start; energy per trio; possible averages (inner limit). Idle in round flow only if settled and stirred.
15. "R/2q_i" in the kill is not a time, as q_i is defined.

## Candidate 2
16. *Energy per trio and possible averages: SOUND* [H], one bounded number per trio.
17. **2B's end: SOUND**, under 1A's conditions. **2A's end: not shown [decides].** It needs settled h, and the page itself says h may grow without end.
18. Under the inner limit a trio waits only if *all three* legs last; the rule also cuts trios that settle anyway. 2B is not idle in decay; the table doesn't say so.

## Candidate 3
19. **Partner term, factor 2 [decides].** Printed: 2. **`inert.py`, `inert2.py` use 4** (8/9 = 4 x 2/9) [H]. Own round solve, two resolutions:

| coefficient | Kaneda's constant | memory | spread per direction |
|---|---|---|---|
| none | 1.72 | | |
| **2, printed** | **1.84 (+7%)** | -20% | **.40** (1.2 in all) |
| 4, program | 2.04 (+18%) | -38% | 1.65 |

   So "+18%", "walkers too fast" and "wrong constant", which put 3 near last, **don't belong to the printed equation**. Neither coefficient is right throughout: at second order 2 is exact for lasting partners, 4 for short-lived ones [H, K].
20. **Shear [decides].** The page doesn't say which wave k is. Exponent at S a = 3, short-lived partner, over its diffusivity [H, K]:

| wave at birth | exact | printed, k held | printed, k drifting |
|---|---|---|---|
| (1,0) | 12 | 12 | 3 |
| (1,1) | 6 | **24** | 6 |
| (1,-1) | 24 | **6** | 6 |

   One reading flips the tilt, the other loses the shear's part. The wall form inherits this.
21. 3B's factor <= 1 is right; its coefficient has the same fault. The end is not proved, as the page says. The *core* (viscosity ends memory on paths through wrinkles) stands for ink and is not refuted for swirls.

## Candidate 4
22. 4A: slope, second order, S t³, energy, averages, "equal to Kaneda in settled round flow": right [H]. The end is sure only if hq beats L's energy growth. One late feeding motion with feed .5, viscosity .1, hq .3 still grows. The switch follows from no equation; the page says so.

## Candidate 5
23. No equation for the phase, so no form. It conflicts with 1(b) unless the wave drifts.

## Section 8: could the tests fail?
- **1:** exact draws, yes. But draws give C, the rule is on G; the two agree only for a Gaussian law. The floor test has no line.
- **2: no.** `push_solved_averages_audit.md` has (1,0), (2,0), (3,0) all held and the exchange settled *without* the rule, since three spanwise legs exchange nothing. (That run had the cap on the answer.)
- **3:** ink in a flow white in time can't fail 3B except for its coefficient: the two-walker equation is exact there. It can fail 3A.
- **4:** yes, the best aimed. **5:** none given.

## May be said
"In a settled state a motion of L - h grows exactly when its births, as booked with that same h, are negative; this is algebra." "With an assumed floor under late births, 1A ends memory in a finite net, provided a solution exists, R stays bounded and possible, and the floor grips every motion." "On two made-up nets the rule acts on about three quarters of the motions, and halving or doubling the floor moves the exchange by about a tenth to a seventh." "2B ends the exchange under the same conditions, not the memory."

## May not be said
That any candidate is derived; that 1B acts only on faults; that late memory follows from births; that 1B or 2A surely ends; that 3 costs 18%, or is excluded by Kaneda; that the net tables show the printed form; that a settled state exists with any rule; anything on accuracy.

## Not checked
Net rows at 5 motions and at .0002; 1A and 4A on nets; 2, 3B, 3C, 4B, 5 in any run; walls for 3; hq >= 0 beyond their logs; outside papers and the "1.5"; the novelty search. `alg`, `order`, `ink`, `inert` have no committed log; I replayed the first two, and `inert2`'s numbers come out of my own solve. `verify_logs.py` not used (.txt files). Nothing refused, no closed file opened, repository unchanged. One process at a time, except that `kan.py` and `net.py` may have overlapped for under a minute (sent together, my slip).
Programs beside this: `alg.py`, `ceil.py`, `ink.py`, `kan.py`, `net2.py` (their coefficient tables, exchange and cap), and logs.
