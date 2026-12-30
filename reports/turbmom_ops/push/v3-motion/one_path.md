# Three legs on one fluid path: how large is the loop then? (Ealhswith, version 3, 30 December 2026)
**Status, 09:20 UTC: computed; JUDGED: upheld with limits** ([report](../../judge/v3_one_path_audit.md); section 6). Sections 1 to 3 were written before any value of the loop. Asked by Ada (07:01 UTC). Same limit as [early_22.md](early_22.md): Gaussian start, flux = a t + b t³, no viscosity. *Not opened:* version 9's work on the same question (later than their sum_page.md).

## 1. The reading
One particle rho(t), its start uniform in the box, the same for all three legs and all times. v(x,t) = u(x + rho(t), t), nothing taken off. Then, exactly,

    dv/dt = B(v,v) + (v(0).grad) v        that is, B1(a,b) = B(a,b) + [ (a(0).grad) b + (b(0).grad) a ]/2

- *Equal-time averages* of v are those of u: the flow doesn't thin or crowd particles. **So b is the same,** and exact = a-part + lines' + L' + closed'.
- A uniform ride drops out: for a constant V added to u the new term takes off what B gives. (On three separate paths it drops out leg by leg.)
- *Labelled when:* no matter. Another label shifts x by a constant.
- *Two-time averages of v aren't diagonal in k:* the particle's point is special. The off-diagonal ones are counted in the lines'. A closure that keeps only diagonal ones loses them; how much isn't computed here.

## 2. What is computed
The graphs of [early_22.md](early_22.md) with B1 for B, by draws (`early_22/one_path.py`): **L'**, no double line; **lines'** (energies changed included); **closed'**, a branch that closes in itself: zero with B, not with B1. 6000 draws, box 4 pi, waves to 12, x0 new in each. Error: standard error over draws; expected .1 to .2 for L', about 1 for the lines'.
*Amended 30 December after a first run that counts for nothing:* it had waves to 8, and the check below failed (b 31 and 13% off at 2.5 and 4). No value of L', lines' or closed' of it was read; the reader stopped on a slip of mine before them. I did see its diagonal rates on one path. With waves to 12, b is .2% off on 24 starts. The lines below are unchanged.
*Agreed with Oddny (07:02 UTC, definitions only):* the same field, particle, average over its place and L'. Two differences in the lines, so both are given. **Mine, the main one:** all averages, off-diagonal ones too, D inside. **Theirs, beside, no word:** only averages of a wave with itself, each line with its own average (so what C = G R drops is inside): lines_d = E + D + the three legs with the diagonal rate c1(k) on one path (`legs_one.py`, `pieces.cpp`). D is that of fixed places here, since <v_k* dv_k/dt> at equal times is half the change of the energy in both. *What only-diagonal lines miss* is then b - lines_d.
**Checks:** without the new term the program gives together.py's numbers, digit for digit. L' + lines' + closed' against b, within 3 errors, or no word. b with waves to 12 against waves to 16, same starts: within 2%.

## 3. Lines
At k0 = 2.5 and 4, each by itself; e the error of L'.
| In this order | Word | What it changes |
|---|---|---|
| sum check missed | none | the program or section 1 is wrong |
| abs(L') + 2 e <= 15% of abs(b) | **One path holds nearly all of it in the lines** | a form with three legs on one path is worth writing down, at this order |
| abs(L') - 2 e >= 80% of abs(L + Y) | **One path is no better than three** | the reading isn't what fails |
| else | **In between** | said with its size beside L (places) and L + Y (three paths) |

Beside them stand -2.73 and -1.17 (L), -2.89 and -4.48 (L + Y), b = -3.78 and -8.14. Different words at the two sizes: both are said, no summary. *What I expect:* at 2.5 no better than three; at 4 in between.
**May not be said:** that one path is the right reading; anything on viscosity, shear, later times or cost; any repair.
**Choices:** the uniform particle; nothing subtracted; off-diagonal averages in the lines; closed' by itself; 15 and 80%; two borders.

## 4. Result (`early_22/one_path.log`; all over a, flux up through k0)
| k0 | b | loop, places: L | missed on three paths: L + Y | **loop on one path: L'** | lines' | closed' | sum | word |
|---|---|---|---|---|---|---|---|---|
| 2.5 | -3.78 | -2.73 | -2.89 | **+1.93 +- .23** | -6.52 +- .76 | -.03 +- .04 | -4.62 +- .76 | **in between** |
| 4 | -8.14 | -1.17 | -4.48 | **+7.13 +- .09** | -15.66 +- .58 | +.02 +- .01 | -8.51 +- .57 | **one path is no better than three** |

*Checks:* the sums meet b within 1.1 and .6 errors; waves to 12 against 16: -.2% at both. The sum check is coarse: at 2.5 one error is 20% of b.
*Beside, diagonal averages only:* lines_d -6.32 and -15.44; left out of b: +2.54 and +7.30.
**My expectation was wrong at both sizes, and I hadn't thought of the sign.** On three paths the lines are too weak; on one path they are too strong, nearly twice b at 4, and the loop has to take that back.

**Why, seen afterwards (not predicted; a picture, not a proof).** The diagonal rate on one path is the fixed places' rate plus k² (u² per component is 1):
| k | 1.5 | 2.5 | 4 | 6 |
|---|---|---|---|---|
| one path less places, computed | 2.24 | 6.24 | 15.97 | 35.95 |
| k² | 2.25 | 6.25 | 16 | 36 |

A plane wave fills the whole box, and nearly all of the box is far from the one particle. There the particle's ride has nothing to do with the local one, so it isn't taken off: a second, independent ride is *added*. To second order in age the average over places then loses k² t²/2 more than at fixed places. Off-diagonal averages, which know where the particle is, hardly count here (lines' and lines_d agree within the errors).
**So this tests one path read by plane waves over all space.** It does *not* test legs taken near the particle; what happens there isn't computed.

**What it says:** at this order, with averages over all space, sharing one path doesn't move the exchange into the lines. At 4 the smallest loop of the three readings is that of fixed places, in this flow, where carriers are as large as the carried.
**What it doesn't say:** that fixed places are the right reading; anything on paths kept near the trio, on viscosity, shear or later times; any repair.

## 5. Beside version 9's answer (opened after section 4 was pushed)
Oddny's [onepath_result.md](../v9-chances-in-motion/onepath_result.md) (4f6de3f78, on claude/v9-chances-in-motion; judged there, upheld with limits): weak coupling, settled, stirred, with losses, trios of given waves. Same definition of the path and of L'; their lines are diagonal only.
| | Oddny | here |
|---|---|---|
| How | by hand: each wave gets exp(i k.rho), then integrals | draws of the graphs; the reason seen afterwards |
| L' against L at places | larger in seven of eight trios, .77 of it in one | at 4 six times as large, of the other sign; at 2.5 .7 of it, of the other sign |
| Reason | the particle's own ride enters each line; the exact trio gets it back between two legs, inside L' | the same factor: rate at places + k² |

Their factor makes my second table an expected result, not a finding. *By hand against draws, in the same box (the judge's sums):* the lines with rate P + k² leave +2.21 and +7.17, against +1.93 +- .23 and +7.13 +- .09 by draws: 1.2 and .4 errors. **I had set endless-size lines against a box's b here** (+2.54, "2.6 errors apart"); that made the gap look that large. This route still needs b from draws, and takes the closed and off-diagonal parts as nothing.
**In both limits, at first order beyond pairs, averaged over all space, one common path puts the particle's ride into each line and the loop has to take it out.** Reading at the particle isn't computed.

## 6. Limits from the judge
- **The sum check can't test the ride:** any factor on the new term leaves b as it is. What supports the numbers is the judge's own check (the program's first two steps equal the shifted field to 2e-16) and the box sums in section 5.
- The numbers belong to a box of 4 pi and one cut, 12; errors are statistical only. On 60 starts, cut 16 against 12 moves L' by +.07 +- .13 and +.02 +- .03. At 2.5 the word is near a border (2.21 by hand against 2.31).
- *At 2.5 one path has the smallest loop in size* (1.93; places 2.73, three paths 2.89). The ordering in section 4 is for 4 only.
- "Off-diagonal averages hardly count" is supported at 4 (+.02 +- .09), not resolved at 2.5 (+.31 +- .24). That lines' is what a closure with all averages would hold is stated, not shown.
- P + k² is shown to second order in age, not as a whole exponential.
- *Choices not listed above:* cut 12 and box; the smooth curve for c1 (degree 6, flat above 7.2); D from fixed places; new seeds after the void run. *That run,* opened by the judge for the record only, would have read another word at 2.5; nothing in the amendment follows it.
- Oddny's "eight trios" are eight cases from four trios.
