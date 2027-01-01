# The breathing push: corrected numbers, and a line that can kill it (Vivienne, 1 January 2027)
**For a judge before any reading. No real series has been opened:** not Ada's seeds 601 to 604, not my own. Used: Ada's printed tables (`kicks/out20b.txt`), my 64 nudges for the mean answer (own seed 91), and made-up linear flows. Claim: [claim.md](claim.md).

## What the made-up flows showed
A linear pair (streak, roll) with the measured mean answer and independent kicks of the measured strength, [toy.py.txt](toy.py.txt). Check: with independent kicks alone its roll is .41 to .42 of the true one (Ada .454 +- .027), its streak .49 (.539).

**1. What is missing, if it were simply added** ([need.py.txt](need.py.txt), [need.txt](need.txt); sums by hand formula, no draws). Kicks put on the *roll only*, strength chosen to give the true roll, .0416:
| memory of the added kicks | 1.4 | **3** | 5 | 9 | 15 | true flow |
|---|---|---|---|---|---|---|
| strength needed | .0041 | **.0023** | .0017 | .0013 | .0011 | |
| streak then | .128 | **.129** | .129 | .129 | .129 | **.130** |
| product then | -.069 | **-.070** | -.070 | -.071 | -.071 | **-.071** |
| force on the roll at one moment | .0053 | **.0035** | .0029 | .0025 | .0023 | **.0035** |

- **The streak comes out right to 1%, and so does the product, though only the roll was given anything.** So *the streak lacks no kicks of its own*: what it lacks it gets through the roll. This wasn't put in and could have failed.
- The force at one moment picks the memory: **about 3**, twice that of the independent kicks (1.37), at the same strength (.0023 against .0021). One assumption: a memory that falls exponentially.

**2. Ada's phase reading doesn't work as it stands.** Share S of the slow kicks in step with the streak, corrected for what chance gives: added kicks read 0 +- .02, as they should; but slow kicks that only grow *stronger* with the streak read 1.5 +- .7 and breathing 2.4 +- 2.7, both with 128 draws. The roll is made of its own past kicks, so phases mix. **Dropped.**

**3. A breathing push makes the streak wild.** A push that varies in proportion to the streak feeds on what it has made. At the strength that holds the true roll:
| b lasts | b, rms (mean push .12) | roll | streak's fourth moment `<|a|^4>/<|a|^2>^2`, sets of 128 draws: median, lowest of 24 |
|---|---|---|---|
| 3 | .092 | .036 | 6.8, 3.7 |
| 3 | .100 | .045 | 12.4, 4.3 |
| 9 | .062 | .036 | 7.5, 3.1 |
| added kicks, any memory | | .043 | **2.0** (chance: 2) |

Kicks that grow stronger with the streak do the same (22 at full strength).

## The prediction and the line
**If the missing half is a breath in proportion to the streak, the streak's energy is far from chance: fourth moment about 9 (4 or more in nearly every set of 128 draws). If the missing kicks don't care for the streak: 2.**
| fourth moment of the streak (0,0,1), true flow, net 20, 128 draws, two errors counted | word |
|---|---|
| wholly 3.5 or more | "the kicks scale with the streak" (a breath, or stronger kicks: not told apart) |
| **wholly 2.5 or less** | **"the breathing push in this form is wrong, and so are kicks that grow with the streak"** |
| else | the number |

Read beside it, no word: the same for the roll; the fourth moment of the whole flow's energy per draw.
**What I expect now:** the second. Real streaks are held back when they grow strong; a fourth moment near 9 would be a very wild flow. I keep the claim up for the test because it is cheap and final for this form.
**A way out I close beforehand:** "the streak is held back at large size, so the fourth moment is small although the push breathes". True or not, it needs a further law for the holding back. If the line is missed, this form is given up and not mended.

**Run:** none. My own recorded series of the free flow (seed 91, 64 draws, t = 30 to 75) and the run for the wave averages (seed 101, 128 draws) hold it; if the series there aren't enough, 128 fresh draws, seed 111, eight minutes. **Free choices:** linear made-up flow; exponential memories; 2.5 and 3.5. **Can't say:** net 40; why the missing kicks last 3; what makes them.

## If it is given up, what stays
One sharp statement for whoever takes the question on: *the swirls that act together kick the roll only, as hard as independent ones would, for about twice as long, without regard to the streak's strength.* The first three parts are inferred here, not measured.

## Who reads it, and on what (Ada, 06:15 UTC, before reading)
Cleared by Ada as a cheap test that can only kill this form; a judge audits the outcome with the page. Read by Ada, not by the author, on seeds 601 to 604 of the kicks run (net 20, 128 draws, all stored times), which hold the streak's series. Errors by leaving out batches of 8 draws. Beside it, no word: seeds 501, 502 and the roll's fourth moment.
