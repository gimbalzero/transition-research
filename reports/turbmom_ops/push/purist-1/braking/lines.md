# The swirls that kick also brake, and so a streak has a strength (Vivienne, 1 January 2027)
**Claim, number and lines, pushed before any run.** Base: [spells](../spells/page.md) (unjudged): a streak feeds the other swirls, E = .767 + 1.2 s^2, and they kick it back with strength E^2. Yet the streak's energy swings like plain chance (fourth moment 2.04). Kicks that grow with the streak alone would make it wild. So something holds strong streaks back.

## The claim in words
**The swirls a streak feeds don't only kick it, they also wear it down. A weak streak has few of them about and is hardly braked; a strong one has raised its own brake. The streak's strength is where the two meet.**

## The number, on paper
Z: the streak's energy over its mean, mean slope squared .52. Kicks D(Z) = (.767 + .624 Z)^2. If Z is to swing like chance, exp(-Z), under kicks short beside its own life, the brake must be (steady state of a chance walk in the plane)

    Gam(Z) = D(Z) - D'(Z) = -.37 + .18 Z + .39 Z^2          in units of D

A nudge of any phase fades at N(Z) = Gam + Z Gam'. Its mean equals the mean of D, as it must. The unit comes from Ada's measured mean fade, .12 ([paper.py.txt](paper.py.txt), [paper.txt](paper.txt)):
| streak at the moment of the nudge | weakest quarter | middle half | strongest quarter |
|---|---|---|---|
| **fade of a nudge** | **-.015 (none)** | .03 | **.43** |

**And a strength:** the brake is zero at Z = .77, slope **s = .63** (peak). Below it a streak grows by itself, above it it is worn down. *This number isn't free of input:* it uses the measured mean slope, and that the streak swings like chance. It says where the balance lies, not yet why.

*Too simple on purpose:* streak and roll taken as one; E taken to follow at once, where it lags by 3.8; kicks taken as short, where they last 1.4 to 3. All three blur the contrast. **So the number is a direction with a size at most.**

## Test
Nudges of 1e-5 on streak and roll of the exact free flow, as in Ada's run, each kept by itself with the streak's energy and E at its start. T(lag) = (G_uu + G_vv)/2 for the quarter of nudges put on the weakest streaks, over the same for the strongest.
| at lag 4 | T weak / T strong |
|---|---|
| no state in the answer (one mean G for all) | 1 |
| paper, if the state stood still over the 4 units | 5.9 |
| **predicted, state fading meanwhile** | **2 to 6** |

| read, two errors counted | word |
|---|---|
| wholly above 1.7 | **"strong streaks are braked harder"** |
| wholly below 1.2 | "no extra brake: the claim is wrong" |
| else | the number |

Beside it, no words: the same by E at the start in place of the streak; lags 2, 6, 8; the four answers by quarter; whether weak quarters grow at all.
**Run:** box 3:2:1, net 20, 64 draws, seed 91 again (the run of the split, kept nudge by nudge this time), t = 30 to 75, followed for 8: about 500 nudges on each part, 128 in a quarter. If two errors exceed .5 in the ratio: 64 draws more, decided on the error alone.
**What would fool me:** a strong streak is likely to be weaker four units later whatever brakes it; that is why a *nudge* is read and not the streak itself. But a nudge feels the chaos of the flow too, and in strong flows that noise is larger: the error is taken by quarter.
**Free choices:** quarters, lag 4, T as measure, 1.7 and 1.2. **Can't say:** net 40, walls, wide boxes.

**Written at 07:09 UTC, while the run was going and unread:** program `brake.cpp.txt` (the split's program, each nudge kept with |a|^2, |v|^2 and E at its start), reader `read.py.txt`. Against the old program over 15 time units the flow itself is the same and the answers agree to rounding; the mean of the single nudges gives the old program's mean answer.

## Two tests added by Ada (07:15 UTC, nothing read)
**Control.** The same reading with the quarters shuffled: each nudge gets the streak energy of another draw. T weak / T strong at lag 4 must read 1 within two errors; if not, the reading is unsound and there is no word.

**Held streaks: does the brake on the roll grow with the streak?** Flow with (0,0,1) held at slope s, roll held at zero, as judged before; in a copy the roll alone gets a nudge of 1e-5 and then moves freely by what the swirls and viscosity do to *it*, the streak still held. No lift-up, no loop, no drifting state: only the brake. Read: fade g(s) = 1/(int_0^8 G_vv e^(-t/2) dt) - 1/2, viscosity .04 taken off.
| brake on the roll | s = .25 | .5 | .75 | .75 over .25 |
|---|---|---|---|---|
| **grows as E** (claim; from the free flow's .243 at E = 1.63) | .13 | .17 | .22 | **1.65** |
| grows as sqrt(E) | .18 | .20 | .23 | 1.28 |
| doesn't care | .24 | .24 | .24 | 1 |

| g(.75)/g(.25), two errors counted | word |
|---|---|
| wholly above 1.35 | "the brake grows with the swirls' energy" |
| wholly below 1.1 | **"the brake doesn't care: the claim is wrong in held flows"** |
| else | the number |

*Against me, known before:* the held *push* per slope didn't grow with E: .138, .131, .129 at E = .876, 1.112, 1.446. If the brake is made the same way, it won't either. I still stake growth; I am less sure than for the last three.
Runs: net 20, 64 draws a slope, seeds 121 to 123, t = 30 to 75, followed for 8.

## The base has changed (07:25 UTC, nothing of this page read yet)
Coraline's audit (`judge/purist_1_streak_feeds_audit.md`) upholds the base with limits. **The lines above stay as pushed.** What they rest on now:
- *Stands:* the streak hands energy to the others and E rises by just that (slope 1.01), about a quarter of what the swirls live on. A large E is followed by a weaker streak (weight -.28): a first sign for a brake.
- *Gone:* that kicks mind the roll only through E (1.27 at once, .87 at lag 3, .66 at 6), and that the streak *sets* the rest. Kicks run 3.7 units *ahead* of E: some waves kick, not E as a whole.
- *The free flow's line is* E = 1.06 + 1.03 s^2 of the past, not .767 + 1.2 s^2. So my paper numbers (.43, -.015, s = .63) stand on a wrong line; they are kept as the numbers that were pushed and mustn't be quoted as a strength.
- For the held test nothing changes: it uses the held flows' own E.

**Side reading added, no word:** quarters by the *roll's* energy at the nudge (the roll foretells E better: .805 against .765).
