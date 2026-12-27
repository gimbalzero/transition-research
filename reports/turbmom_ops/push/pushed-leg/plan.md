# Which path does the pushed leg use? Test design (Gerlinde, 27 December 2026)
**JUDGED (Ermelind, `judge/push_pushed_leg_ruling.md`, 27 December 2026): section 1 sound with limits; the test is NO GO, not run and withdrawn.** These words replace the text below where they differ:
- Section 1: "N, U and A are three ways of sorting one exact term. Which is nearest depends on what is weighed: A for J with slow partners, N for the energy given to a leg in the equilateral and 1:1:1.41 trios."
- Table: "Crossed pairings, slow: -.4 to 3c for J; with real kicks and the energy transfer from about -26c to +35c in the four trios tried."
- Section 2, add: "J sums over all trios the marked one is scattered into, with averaged polarisation and no gradient. It isn't the memory in the exchange."
- Section 6, A: "J falls as three un-nudged legs would; nothing about how fast N forgets in the exchange."
- Sections 5 and 7: "Not run; withdrawn by ruling."

Read at a3d9575a. A design, one hand, unjudged. **The reading at q/k = 1/4 and 4 was not run.**

## 1. By hand: the whole average can't tell N from U
**Order.** Without main flow and viscosity, from a Gaussian start, the trio average is T = t sigma + O(t³). N and U first differ at t³, with one extra partner pair e. **Everything the closure drops enters at the same order:**

| Dropped at t³ | Size beside N - U (= 2c per pushed leg, slow partner; c = \|e\|²K/15, K the partner's energy) |
|---|---|
| Loss read on paths, average taken at places | 160c per leg against 8c at q/k = 1/4; .6c against .5c at 4 |
| Trios that hang together at the earlier time | on Sigrun's start, as large as the forgetting itself |
| Crossed pairings (e acts on one leg, e* on another) | 0 to 3c slow; at q/k = 4 up to 24 times N - U |

So no number of draws on the whole average separates them.

**The leg isn't an observable.** The exact t³ term is one number. N, U and A split it into "product of three legs" and "rest", and moving a piece from one to the other changes nothing. A test can only say *which product leaves the smaller rest, for a stated quantity*. That the pushed leg "is" un-nudged is a statement of derivation.

**Disagreement with the ruling ("the other two are C").** Take three weak marked swirls in a sea of partners. By matching waves, each is moved by the *same* linear operator: the pushed one and the two older ones. On the sea's path that makes all three legs un-nudged. C has an extra piece, the old swirl's own pull on the path. A shift shared by the trio leaves the product summed over space unchanged, so this piece is cancelled by the same pull on the other two legs, which the closure drops. C = G R stays right for a two-time average; it doesn't follow that a trio's leg is C. **So A isn't "expected wrong" here; by hand it is the nearest.** This needs a judge.

## 2. The quantity
J(t): give three weak marked swirls a, b, c (waves k1 + k2 + k3 = 0) at time 0, one of them being the kick. Move each by the exact linear motion in the partners' field w: da/dt = -P[(w.grad)a + (a.grad)w]. J is the box mean of a x b x c, contracted with its own start, averaged over polarisations and over w, divided by its start. It is the derivative of the trio average by a push at the start only.

    J = 1 - W t²/2 + ...      W is the reading, in units of c

- The start is Gaussian, so trios that hang together are absent. Places or the sea's paths give the same J exactly, so carrying is absent. **Only crossed pairings remain.**
- Slow partner, by hand: W = 18 - (3/2)(m12² + m13² + m23² - 1), m the cosines between the waves. **In a right-angled trio the crossed part is zero.** Legs: nudged 8, un-nudged 6 (the judge's 3/4, met by a second route).

**Net.** Round box, no mean flow, no walls, no viscosity. Marked trio: equilateral, right-angled 1:1:1.41, right-angled 3:4:5; a flat one (1:1:1.9) reported only. Partner: one wave pair e, \|e\|/\|k1\| = 1/4 and 4, all directions. Pairs of different e add at this order.
**Order:** t² in J (t³ in T), exact term by term. **Draws and time steps: none**; the average over e is a quadrature with 12 and 24 points, which must agree to 1e-4.
**Program:** `legs.py`; the reading needs `--decisive`. **Second hand:** the judge's own program, or a march in time with 4 step sizes and W from J at t -> 0.

## 3. Controls with known answers (run; `controls.log`)
| Partner | Trio | by hand | program |
|---|---|---|---|
| q/k = 1/160 | equilateral / 1:1:1.41 / 3:4:5 / flat | 18.375 / 18 / 18 / 15.8205 | 18.374 / 17.999 / 18.000 / 15.8206 |
| q/k = 160 | the same, crossed part alone | .375 / 0 / 0 / -2.179 | .3754 / .0006 / .0009 / -2.178 |

12 and 24 points agree in every digit. Still to do before the reading: J at places against J on the sea's paths, by a time march (must agree to 1e-3).

## 4. Prediction, written before the reading
Rival values come from the judged kernels and carry no error. U is given for each choice of pushed leg.

| W | N | U | A | **I expect** |
|---|---|---|---|---|
| 1/4, equilateral | 23.36 | 21.52 | 17.84 | **17.0 ± .3** |
| 1/4, 1:1:1.41 | 23.47 | 21.55 to 21.63 | 17.87 | **17.1 ± .3** |
| 1/4, 3:4:5 | 23.59 | 21.65 to 21.75 | 17.90 | **17.3 ± .3** |
| 4, equilateral | 1.46 | 1.58 | 1.81 | no use: rest over N - U above 3 |
| 4, 1:1:1.41 | 1.92 | 2.04 to 2.13 | 2.36 | **1.0 ± .4**, all miss |
| 4, 3:4:5 | 2.62 | 2.74 to 2.89 | 3.20 | **1.4 ± .5**, all miss |

How I got it: the controls at 1/160, 1/40 and 1/20 continued as (q/k)²; at 4, the controls at 40 continued as (k/q)². The error is my guess for the next power. **So the slow row is nearly known already. It confirms the hand result and isn't a blind test.**

## 5. One line per word (fixed; q/k = 1/4 only, all three trios must agree)
A rival is *met* if its miss is less than half its distance to the nearest other rival: .9 for N and U, 1.8 for A.
- **N:** met by N in all three. **U:** met by U in all three, for every choice of pushed leg.
- **A:** met by A in all three. (Added: without it, my expected outcome would be hidden under "neither".)
- **Neither:** no rival met in all three. **No decision:** a control or the 12/24 agreement fails, or the trios name different rivals.
- q/k = 4 gives no word. It is printed beside them, with the size of the rest.

**A miss of all rivals** is reported as: "No product of three single legs gives the trio's first forgetting; the rest is so many c, against 2c between N and U." It isn't a failure of one leg, and no factor may be taken from it.

## 6. What a word means
| Word | Means | Doesn't mean |
|---|---|---|
| N | today's product leaves the smallest rest in J | that the pushed leg is nudged |
| U | one leg un-nudged leaves the smallest | that the reading in walls may change |
| A | the trio at birth forgets as three un-nudged legs; N forgets too fast, by about a third in W | that C = G R is wrong, that G in C may be un-nudged, or anything about equal sharing |

No word reaches: later ages, full answers, partners of like size, main flow, viscosity, walls, the constant 1.72, or the transfer (J has no gradient in it, and its polarisations are averaged, not those of a real kick). The slow result can't be carried to fast partners: there the controls already show all three products missing by more than they differ.

## 7. Cost and advice
Reading: under 10 s on one thread. Second hand by march: about 10 minutes (guess, not timed). Disk: under 1 MB.
**Advice:** send section 1 to a judge first. The choice of leg is decided there; the reading only confirms it. Don't build U on the strength of the ruling's sentence alone.

## 8. Seen, and not checked
**Seen:** `legs.py` without `--decisive`: all rival values at 1/4 and 4, exact W at 1/160, 1/40, 1/20, 40, 160 for four trios. The judge's 3/4 and 5/4. The words' lines were set after this.
**Left ambiguous:** which split is right when partners are as large as the swirl (crossed pairings can't be removed there), and whether an un-nudged product keeps equal sharing (the ruling says it isn't guaranteed).
**Not checked:** a second hand on anything here; the cancelling of the old swirl's pull, beyond the algebra; a real kick's polarisation; Kaneda's 1981 paper.

**Status (coordinator, 27 December 2026):** a plan, stored word for word; judge Ermelind rules on section 1 and the lines. The reading isn't run before that.
