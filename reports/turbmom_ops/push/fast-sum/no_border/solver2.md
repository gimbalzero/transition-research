# The cap in factors, second set: lines fixed before the runs (Fitzwilliam, 2026-12-26, asked by Ada)
[solver.md](solver.md) stays as it is: **not met by its lines** (58 of 72), because the cap it was compared with was looser than the line. No line there is changed. Here are new cases and new lines for what it left open. "Certified" means its three limits: room -1e-8, price 1e-8, gap 1e-3 of the weakest r.

| Set | Cases | Line |
|---|---|---|
| **1. Blocks from a flow,** read only | every block of C7's steady state (Re_tau 20, remade by the bench's own rounds) and of net A's last kept state; what is left is E T, with E the exact linear step of that state's own flow (fading left out) over ages 0.05, 0.1, 0.2, 0.4, one after the other | every map whose weakest r is at least 1e-12 is certified. Weaker ones: certified or marked, counted apart. Blocks with an average not above zero have no A: counted, not tried |
| **2. Two and three motions empty** (r = 0 exactly) **or of nearly equal tiny energy** (1e-15 to 3e-15); and one empty; and none under 1e-4 | sizes 4, 8, 16; five seeds each; the rest from 1 to 1e-3; what is left is E A | M B: within 1e-4 of B of the nearest point, shown by the slope at the true A alone. The program says by itself "memory not settled" in at least 9 of 10 cases with two or three, and never where all r are 1e-4 or more. One empty motion: told, no line (the judge found one limit, reached slowly) |
| **3. Right at a kink** | maps built backwards from a chosen answer, sizes 4, 8, 16, weakest r 1e-4 and 1e-10, five seeds: D of rank p, and 1 - K K^H with p + 1 zero directions, so one motion is just at the point of being cut; also with B changed by 1e-10 and by 1e-6 of itself | certified, all; at the kink M B, each motion over sqrt(r), within 1e-4 of the chosen answer |
| **4. Agreement with the present cap at its tight setting, 1e-14 of the largest** | the 72 kinds of solver.md with new seeds 3, 4, 5; by the inside way (`cap`), which shares nothing with the present cap | M B and M G as in solver.md within 1e-6 where both are certified; both certified in all 72 |

**How the program will tell that the memory isn't settled:** A is changed twice, at random, by 1e-6 of its largest amplitude (r = 1e-12, the reach shown so far). If a row of M G then differs between the two by more than 1e-2 of G's size, it says so. This uses no knowledge of which motions are empty.
**Word:** "through" if all four hold; else the first that fails, and where.
**Then:** `cap_quick` goes to Emmeline as the only cap of the new search program; their frame test is the second hand.

# Result (16:35 UTC): set 1 holds, sets 2, 3 and 4 miss. Word: not through
Logs: [C7](s2_c7.log), [net A](s2_neta.log), [empty](s2_empty.log), [kink](s2_kink.log), [agreement](s2_agree.log).

| Set | Found | |
|---|---|---|
| **1. Blocks from a flow** | C7: 64 of 64 maps certified. Net A's state 16 (energy 0.243): 408 of 408 with weakest r at least 1e-12, and all 20 weaker ones | **holds** |
| | 19 of net A's 126 blocks have an average not above zero, so no A: not tried | |
| **2. Empty motions** | M B: within 5e-5 of B in all 90 cases, proof by the slope | holds |
| | "memory not settled": said in 0 of 60 cases with two or three; never wrongly where all r are 1e-4 or more | **misses** |
| **3. At a kink** | certified 89 of 90; one left a price of 2e-8 (line 1e-8), at size 8, weakest r 1e-10. At the kink M B within 4e-6 of the chosen answer | **misses by one** |
| **4. Agreement, present cap at 1e-14** | M B and M G apart by up to 2e-6 (line 1e-6), at weakest r 1e-8 and 1e-12; 71 of 72 certified by the inside way | **misses** |

**Why**
- **Set 2: my test was wrong.** It changed A and held what is left, B, fixed. In the equation B = E A moves along. With B fixed the empty motions stay fed by the others, and there the memory is settled. My line was too simple as well: with B moving along, a first look (not a test) gave 0.3 apart in some cases with two or three empty motions and 1e-5 in others. It seems to hang on whether they are cut among themselves. `settled` now moves B along, from birth on. **It hasn't passed any line yet.**
- **Set 3:** a motion cut by only 1e-3 is nearly a double root, where the last Newton steps hardly move. On two more sets of 90 (seeds not named beforehand) 90 and 87 were certified. A line search didn't help. So **about 1 to 2 in 100 maps within 1e-10 of a kink come back uncertified**, marked as such.
- **Set 4:** a price of 1e-8 allows an answer off by more than 1e-8 in a weak motion. The inside way stops as soon as it meets its lines; so 2e-6 is what the certificate allows, not a disagreement about the cap. That is a reason, not a proof.

**What it means for the search program.** `cap_quick` can be its only cap if an uncertified map ends or shortens a step, and never passes. On the two flow states none came. The word "memory not settled" isn't ready.

*Since then:* `settled` has a third set of its own, [solver3.md](solver3.md).
