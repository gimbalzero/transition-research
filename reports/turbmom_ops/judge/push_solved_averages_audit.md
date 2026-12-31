JUDGE REPORT  mode=AUDIT  item=`push/solved-averages/`  commit=e57b0ac5  (Kordula, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
The solved states and the held wave are real; my own program finds both. The letter "form 1 ALIVE" is read correctly from the lines, but may not stand alone. **Three things fall:** "the cap can feed" as something new and general; "the cap alone can hold only a wave that hands on net energy"; and "a trio needs three legs, and the other two are dead" as the general reason for the exchange.
Marks: [H] by hand, [K] own program, [T] taken over from logs. `own.py` shares no code with the item. It writes out all waves, uses no wall-mirror mask, solves the wall pressure its own way, steps in age differently and has its own caps.

## Rulings
**1. Lines and verdict: SOUND WITH LIMITS [decides]**
- *Hash agrees.* Lines and results came in one commit, so the order rests on the author's clock.
- *ALIVE follows by the letter* [T, all logs]: both nets end at .002 and .0002 with 3 and 4 motions, half steps too, main flow larger, way 2 agrees. N1 at .02 doesn't count, as the report says. FORM DEAD isn't met: it asks for 3 *and* 4 motions.
- *"Outside the lined motions" isn't quite right.* The lines name "5 + 5 once if time allows". Inside is 5 motions at .002, and it **ends** on both nets. Outside are .005 (only allowed in place of .0002) and 6 motions.
- *"State itself: 0 to the digits solved" measures nothing* [limits]. At 2T and 4T the iteration stops after one march, since the old R already passes. The steadiness of X carries the claim, and it is enough.
- **Words that may stand:** "ALIVE by the letter, for 3 and 4 motions on two nets" *together with* "'a solved state surely ends its memory' is refuted for this closure by three cells". A claim with "surely" falls by one solid counterexample, lined or not. It isn't a lined FORM DEAD and may not be booked as one.

**2. The states: SOUND, with one limit** [K]

| cell | residual of their R in my program | survivors | growth, waves (0,1) (0,2) (1,0) (1,1) |
|---|---|---|---|
| N1, 4 motions, .002, ends | .0016 to .0022 (base step), .0002 to .0005 (half-step state) | 6e-17 1e-17 1e-41 4e-40 at 4T | -1.0 -1.1 -2.6 -2.5 |
| N1, 5 motions, .005, held | .0008 | (1,0): .069 (.068) at age 72 | -.27 -.24 **+.42** -.18 |

- Energy sum 1e-14 or less; all averages possible; F as defined (built independently). True pressure in h: same numbers from my own wall-pressure solve.
- *From another start (state I) my own iteration reaches the same held state:* distance .007, survivor .069, growth .43.
- *Limit:* "residual <= 1e-5" holds at the item's own step. As the step goes to zero the base-step states of the two cells tried miss the line of .001 (.0022, .0027 at .0002). The half-step ones pass (.0005, .0007; N2 5 motions .0012 at my coarser step). No reading changes.
- *Starts I and II:* .0013 or less, right [K].

**3. The held wave: SOUND as real; its cause is h; "for ever" depends on the cap [decides]**
- *Not net heights, step or iteration* [K]: N1 5 (96 heights, .0684), N1 6 (80, .0606), N2 5 (96, .0266).
- *h feeds it* [K]: rate of the held answer from viscosity -.07, main flow **0**, h +.44. Without cap mine blows up at age 21.6.
- *What it is, not in the report:* 100% spanwise velocity, the same all across the span (N1 5, N1 6, N2 5). The main flow can do no work on it. The in-plane half of (1,0) dies (-.34 to -.40).
- *Other admissible caps, N1, 5 motions, .005* [K] (all keep G R G^H <= R and rest when not needed):

| cap | R given | R solved anew with that cap |
|---|---|---|
| nearest in energy (item) | held .068 | held .069 |
| nearest in the R-measure | held .061 | held .027, growth +.19 (R moved .21) |
| whole answer scaled | held .031 | **ends: 1e-6 at age 60, growth -.048; finer step the same** (R moved .51) |
| page's map (9) | held .053, still moving | no solution in 45 rounds (residual .022) |

  For *given* late h with growth > 0 every such cap holds something [H]. For *solved* states the end itself hangs on the cap, a choice nothing forces.
- "Half step .061" and "56 heights .061" for N1 6 are right.

**4. "The exchange needs no last age": the numbers SOUND, the reason UNSOUND as a general one [decides]**
- True in all solved cells [T], and in mine (change 3e-11 at 5 motions).
- **The open case is settled for one net** [K]. Own solve, waves (0,1) (0,2) (1,0) (1,1) (2,0) (3,0), nu .005, same F:

| motions | held | exchange after age 60 |
|---|---|---|
| 5 | (1,0) at .041; (2,0) dies slowly (-.05) | no change |
| 6 | **(1,0) .039, (2,0) .041 to .042, (3,0) .025: a whole trio, all at the cap to age 120** | **no change (1e-30)** |

  Residual 3e-4 (1e-3 at finer step and 80 heights), averages possible, main flow larger in the sum and in 8 of 14 waves counted with mirrors (3 of 6 without). One net, one start. Without (0,2) and with 5 motions everything ends.
- *Why* [H, K]: all three rests are pure spanwise velocity of waves without variation across the span. Such motions carry nothing of each other: w d/dz of anything is 0. The coefficient is exactly 0 for three spanwise legs. It isn't 0 with one in-plane leg, but the in-plane halves die (-.86, -1.4, -2.2).
- So *(1,0), (2,0), (3,0) held together don't by themselves bring the last age back.* Nor is the exchange safe in general: held legs that do exchange aren't excluded. The item's own must-fail control (R given, not solved) keeps (1,0) and (1,1) and changes by .31.
- With (1,0) and (2,0) in one net, one held wave enters a trio twice: (1,0) + (1,0) = (2,0). "One held leg doesn't spoil a trio" is about the item's two nets.

**5. Section 3, by hand**
- *(L - h) x = w R^-1 x: UNSOUND as printed for the wave it is meant for.* The held wave **turns**: (L - h) x = (w R^-1 - i om) x, om 1.19, miss .01 [K]; without om the miss is .94. The item's own `point.log` lists *no* held level for all three held cells, and the report doesn't say so. For (0,2) with memory off om = 0; .384 is right [K].
- *Level x^H R^-1 x = 1, one part per symmetry class:* SOUND [H, K].
- *"L R + its mirror = -(X + F), so X + F must have a negative direction": SOUND* [H]; turning doesn't matter. The bold sentence made of it is **UNSOUND**: it is a direction, not the wave. Counterexample in the item's own state, N1 4 motions .002, memory off: (0,1) hands on **-.036** of its energy per unit time (it is fed on balance) and is held at .164. With 5 motions .005: -.057, held at .456 [K].
- *"(L - h)R + mirror negative, the end is certain": SOUND* for the nearest-change cap [H]. That cap is X = (1 + Lam)^-1 B, Lam >= 0, Lam(R - X X^H) = 0, so it can only lower tr X^H R^-1 X, and the motion lowers it too. It must stay so at all late ages, with a margin. Sufficient, not necessary.
- *"The cap can feed (new)":* **not new.** `judge/memory_under_the_cap_derivation.md` has it: "The cap can keep alive a motion that would fade without it", in a *solved* made-up sheared box, with the turning, the certain end and the direction-not-wave point. The theory book's page repeats it.
- *It is a property of caps that measure change in energy* [K], memory off, (0,2) at age 400: nearest in energy .3844, page's map .3844; nearest in the R-measure 0, whole answer scaled 0. By hand: caps in the R-measure can't hold one motion that L lets die.
- "The judge is right for the sum of squares, not for the end" is fair, with these limits.

**6. "A few motions make a solved state too easy": SOUND WITH LIMITS, a trend, not a law**
- *Shown:* at .002 the solved state holds over 100 times the made-up energy with near-equal shares, and dies because of it (`why.log`) [T]. Lifetimes rise with motions, 3 to 6. Two nets, one stirring, one main flow.
- *Not said:* the main flow is **held fixed** whatever the swirls take from it, so nothing limits this energy but the few motions' viscosity. That is a second cause beside the small net.
- *Viscosity:* lower is easier only at a fixed number of motions. The runs say nothing on low viscosity with enough motions.
- *They don't say:* that finer nets hold (N2 6 at .002 ends), that they end, or anything about a real flow between walls. No row converges in motions.

**7. Full kernel, slips**
- *NO DECISION: fair.* "Leaning to a hidden last age" is weaker than it sounds. The one state is N1 at .02, P .3, where stirring is the larger source in half of the waves, so by the lines it doesn't count; and its last age is 1.5 lifetimes, not 8.
- *Capped control at first:* touches no verdict; the later logs and `off.py` have it right [T]. *One start at .0002 and .005, the warm start:* said, harmless. *Form 3:* rightly without a verdict.
- *"Two programs" for the held wave* shared the coefficient tables and the solved R. Mine doesn't share the tables.

## Corrections in exact words
- Result, second sentence on: "The memory ends with 3 and 4 motions, and with 5 at .002. It doesn't with 5 at .005 (both nets) and 6 at .002 (N1): there h feeds a wave of pure spanwise velocity, and the cap holds it. **'A solved state surely ends its memory' is refuted for this closure.** By the letter, for 3 and 4 motions, form 1 is ALIVE."
- Section 1, state: "of the state: not measured, since the old R already passes at 2T and 4T; it follows from Y." Residual: "at the program's own step; about .002 to .003 for base-step states as the step goes to zero, .0002 to .0007 for half-step ones (cells checked)."
- Section 1, exchange: "In these nets at most one wave is held, and it forms no trio with itself."
- Section 3, head: "The cap can feed (known: `judge/memory_under_the_cap_derivation.md`; here seen between walls)". Add: "Only with caps that measure change in energy; in the R-measure the same wave dies."
- Section 3, formula: "(L - h) x = (w R^-1 - i om) x, w > 0, om the turning of the wave. `point.py` looks only for om = 0 and so lists none for the held cells."
- Section 3, bold sentence: "**The cap alone can hold only a wave that hands on energy in some direction; the wave as a whole may be fed.**"
- Section 6, row 2: "refuted; three cells, two nets, two steps; the end depends on the cap too". Row 3: "holds in every solved cell, not in general".
- Section 6, last: "Nets with (1,0), (2,0), (3,0): a judge's solve with 6 motions holds all three, and the exchange still settles, since three spanwise legs exchange nothing."
- Book entry: the same changes. "Broke on", second half -> "'the cap can't feed' is true of the sum of squares only (known)". "Unsure": strike "whether another cap map also feeds".

## May be said (widest)
"On two small nets between walls with a fixed main flow, linear motion with pressure forgetting and the cap has steady states with possible averages, found by two independent programs. In every solved cell the exchange is settled by eight lifetimes. The memory itself ends with 3 and 4 motions but not surely: with 5 or 6, h can feed a wave of pure spanwise velocity, which the cap then holds. Whether it is held in a solved state depends on the cap chosen. In one net a whole trio of such waves is held and the exchange still settles, because they exchange nothing."

## May not be said
That form 1 ends its memory; "alive" without "3 and 4 motions"; that it is FORM DEAD by the lines; that the steady exchange never needs a last age; that the cap's feeding is new or belongs to every cap; that lower viscosity is easier in a real flow; that finer nets hold, or end; anything on the full kernel beyond "undecided"; anything on accuracy, stress or a benchmark row.

## Not checked
Real-time marches, form 2, form 3, exchange draws, `why.log`, the .0002 cells beyond one residual (N1, 4 motions): logs and programs read only. N1 8 motions. Held in-plane or slanted trios in a solved state: none found, none excluded. The page's map in a solved state. Finer steps or a second start for my six-wave net; more than 6 motions; stability of any state. `verify_logs.py` can't take .txt files. The declared count of marches.
Row guard asked before my first solve: clear at all four viscosities. Nothing refused, no closed file opened, repository unchanged, never more than two of my processes.
Programs and logs beside this: `own.py`, `chk1.py` to `chk9.py`, `trio.py`, their `.log` files. `chk2` and two `trio` runs were stopped by me to save time.
