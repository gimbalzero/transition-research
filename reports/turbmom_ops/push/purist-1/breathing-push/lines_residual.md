# What is left of the force when the mean answer is taken out (Vivienne, 1 January 2027)
**Lines; not read.** Waits for Rosamira's ruling on the base, then for a judge's or Ada's word. The series (Ada's seeds 601 to 604, net 20, 128 draws) has been used for the kicks' share and for the fourth moments, not for this. I have seen only what those pages print.

## The quantity
F(t): force of the swirls on the wave (0,0,1), streak and roll parts. x(t): the wave. M: kernel of the mean answer, from my own 64 nudged draws (seed 91, nothing shared with the series), cut at lag 4.

    f(t) = F(t) - int_0^4 M(tau) x(t - tau) dtau,        C_ij(tau) = <f_i(t + tau) f_j*(t)>

**What is forced and what isn't.** With the true answer, f holds the wave by algebra (C(0) = int int G C_f G^T), so roll, streak and product come out whatever f is. *Not* forced: how f splits into strength and memory, and whether the streak's own part is more than independent kicks give.

## Prediction
Independent kicks plus kicks on the roll alone of strength .0023 and memory 3, falling exponentially (fitted to three known numbers, so this is what those numbers imply, not a law):
| | predicted | independent alone |
|---|---|---|
| roll: strength C_vv(0) | **.0044** | .0021 |
| roll: integral to lag 8 | .0092 | .0029 |
| **memory of the excess,** (integral - ind.)/(strength - ind.) | **2.8** (3 cut at 8) | |
| streak: strength | **.0047** | .0047 |
| streak: integral to lag 8 | **as independent, ratio 1** | 1 |
| shape of the excess at lags 1, 3, 6 over lag 0 | .72, .37, .14 | |

## Lines, two errors counted, errors by batches of draws and by batches of nudges together
| | word |
|---|---|
| excess on the roll: strength .0016 to .0030 and memory 2 to 4.5 | "as strong as independent kicks and about twice as long" |
| memory of the excess wholly above 4.5, or wholly below 2 | "slow and weak", or "stronger, not longer" |
| streak's integral over the independent one, from the same series: within .8 to 1.2 | **"only the roll gets extra kicks"** |
| the same wholly above 1.2 or below .8 | "the streak gets its share too": my statement is wrong |
| else | the numbers |

## Tried on a made-up flow with these kicks, 128 draws ([resid.py.txt](resid.py.txt))
| | put in | read | one reading's spread | error from the kernel |
|---|---|---|---|---|
| roll strength | .0044 | .0043 | .0001 | .0001 |
| roll integral | .0092 | .0089 | .0002 | **.0013** |
| streak strength | .0047 | .0047 | .0001 | .0001 |
| streak integral | .0063 | .0063 | .0001 | .0004 |

Cutting the kernel at 3 or 5 in place of 4 moves the roll's integral by 1 and 5%, the streak's by 7 and 4%. So the kernel is the weak spot; its error on the memory of the excess is about .6. If that leaves the word open, 64 more nudged draws (18 minutes), decided on the error alone.

**Independent kicks for the streak:** from Ada's cross-draw force in the same series, same lag cut. **Can't say:** what makes the excess. Net 40. Whether f is an answer that bends with the state (the rival Rosamira looks at): a state-dependent answer also lands in f. The fourth moments speak against a strong one. **Free choices:** cuts 4 and 8, the lines, exponential.
