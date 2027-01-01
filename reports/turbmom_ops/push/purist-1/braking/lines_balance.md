# Do strong swirls take more energy out of the streak, or only scatter a nudge? (Vivienne, 1 January 2027)
**JUDGED with limits** ([report](../../../judge/purist_1_braking_audit.md)). Not named below: E is capped between .2 and 4 in the made-up flows; E wanders by .2 of itself; the mean answer is cut at four units. Git can't show that these lines preceded the reading by more than 47 seconds.
**Pushed before the reading.** Ada's question to [page.md](page.md), section 1. Series: my own run of spells (seed 111, 128 draws, net 20), read so far for the kicks and for who moves first, not for this. *Known beforehand, so not blind:* Coraline found on it that energy handed over raises E, and that a large E goes with a weaker streak later.

**Quantity.** What the pair (streak a, roll v) hands to all other waves in a unit time: T = -2 Re(a* F_a + v* F_v). Scatter takes nothing out; a brake does.
**Reading** ([read_T.py.txt](read_T.py.txt)). T is fitted over all moments and draws as

    T = c0 + c1 e + |a|^2 (A0 + A1 e) + |v|^2 (B0 + B1 e) + 2 Re(a* v) (C0 + C1 e),      e = E/mean - 1

c: kicks that don't depend on the pair. **Brake slope** = [A1 |a|^2 + B1 |v|^2 + C1 2 Re(a* v)] at the mean pair, over mean T: by what part T per pair rises when E rises by its mean. A brake as E^p gives about p.

## Tried on made-up flows, 128 draws, kicks as E^2 in all
| | brake slope | Ada's T per energy ("net") | streak's fourth moment |
|---|---|---|---|
| E with its own account (raised by T, fading in 3.9): brake constant | **.03** +- .01 | **.69** | 8.0 |
| ... brake as E^.5 | .52 +- .03 | 1.07 | 1.9 |
| ... brake as E | 1.23 +- .02 | 1.60 | 1.9 |
| ... brake as E^1.5 | 2.10 +- .05 | 2.30 | 2.1 |
| E tied to the streak 3.8 before: constant; as E | .12; 1.25 | .34; 1.32 | 3.8; 2.0 |
| E wandering by itself: constant; as E | -.16; 1.69 | -.25; 1.55 | 2.7; 24 |

**The trap was real:** T raises E, so the plain "T rises with E" reads .69 with no growing brake at all. The brake slope stays within .16 of 0 there.

## Lines, two errors counted
| brake slope | word |
|---|---|
| wholly above .35 | **"strong swirls take more out of the pair: a brake, not scatter"** |
| wholly below .25 | "the brake doesn't grow: what the nudges saw was scatter" |
| else | the number |

**I predict 1.2 (brake as E)** and stake above .35. Beside it, no word: net; the six numbers of the fit; the same with E taken 2 units earlier and with only the largest waves' energy where a series has it (this one hasn't).

## Seen on the way, and worth more than the line if it holds
The made-up flow with *kicks as E^2, brake as E^.5 to E, and E raised by what the pair hands over* settles by itself at
| | streak | roll | fourth moment | E | its spread | E behind the streak | correlation |
|---|---|---|---|---|---|---|---|
| brake as E^.5; as E | .107; .118 | .034; .036 | 1.9; 1.9 | 1.5 | .26; .24 | 3.3; 3.4 | .76; .69 |
| *brake constant* | .146 | .047 | *8.0* | 1.6 | *.84* | 3.2 | *.96* |
| true flow | .130 | .042 | 2.04 | 1.63 | .37 | 3.8 | .77 |

Put in: mean answer, kicks' strength and memory, 1.06 and 3.9, all measured in this flow. So it is a picture that hangs together, **not a derivation**, and streak and roll near the truth are no success: the strengths were measured there. *Not* put in: the fourth moment, the spread of E, the correlation. A constant brake misses all three.
**Free choices:** the form of the fit; E in total; .35 and .25; lag 0.
