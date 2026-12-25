EXAMINER REPORT  mode=EXAMINE  commit=f2bda87fdefe8798036740f7309dede42b37d44a

# Round four, sections 0, 1 and 4 of the marks (Severin, 2026-12-25)

Paper and random fields only. No flow was solved or stepped in time; solves counted: 0. No box, weak-shear or slope number was computed. The advocates have not replied yet.

## Verdicts
P pass, B between, K kill, - no answer. Line 1.7 has no mark yet, by the coordinator's decision. R Rosalind, T Tancred, L Leontine.

| Form | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.8 | 1.9 | 1.10 | 1.11 | 1.12 | Cost | Form |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 strangers | B | - | **K** | P | P | B | P | P | P | P | P | **stop** | **DEAD** (1.3) |
| R2 stand-in carriers | B | - | **K** | P | P | B | P | P | P | P | B | **stop** | **DEAD** (1.3) |
| R3 meet once (parked) | B | - | B | P | **K** | B | P | P | P | P | B | **stop** | **DEAD** (1.5) |
| R4 drop what the mean breaks | B | - | **K** | P | P | P | P | P | P | P | B | can't pass; stop undecided | **DEAD** (1.3) |
| TA lots (parked) | B | - | **K** | P | P | B | - | P | P | P | B | stop if averaged like the rest | **DEAD** (1.3) |
| TB windows | B | - | P | **K** | B | B | P | P | P | B | B | between | **DEAD** (1.4) |
| TC moving swirls (parked) | **K** | - | - | **K** | P | P | **K** | B | - | P | B | **stop** | **DEAD** (1.8) |
| L1 ladder | B | - | P | P | P | **K** | P | P | P | P | B | between | **DEAD** as written (1.6) |
| L2 one tile, own record | B | **K** | P | **K** | P | - | - | - | - | - | - | - | **DEAD** (1.4) |

**Ideas (cores): all three PARKED, none dead, none alive with a working form.** No form passes the cost line. L1 is the nearest miss: its kill rests on an unwritten rule, not on wrong physics, but see (b).

## Decisive numbers (scripts and logs beside this page)
| Test | Line | Found | Second way |
|---|---|---|---|
| 1.3, effect of a long carrier, 30 to 300 times larger | falls 10 times | exact 10.0; **strangers 1.0; R4 1.0** (three borders) | strangers: counting pairs gives no R; R4: sqrt(f(1-f)), equal to 3 digits |
| 1.3, R2 with a streak present | same | sliding of waves against streak 1.4 of the carrying, **no R in it** | by argument only |
| 1.4, my own energy sums, R1, R2, R4, L1 | 1e-10 | 1e-17 or less | controls 1e-3 to 4e-3, as they must |
| 1.4, TB: loss at a stand-in place against gain of a real child | equal | **0.142 against 0.225** | <e.A> = -0.1073 by covariances and by a time integral |
| 1.5, R3: change of an energy that has just reached zero | not below 0 | **-0.21** | known failure of this class (from memory) |
| 1.8, TC: velocity at the wall | 0 | **-8 h² a g** in both wall directions | by hand: y² differentiated twice |
| L1: push of large swirls on smaller ones across a tile edge | 1 | 0.22, 0.23, 0.24 at M = 4, 8, 16 | counting pairs: 0.21, 0.23, 0.24, limit 1/4 |

## Rosalind
**R1.** Energy closes (confirmed). It fails 1.3 because each copy's small waves are pushed by other copies' long waves, each with its own shift. The exact effect is one common shift. The card says so itself (weak point 1).
- *Another name:* the random-coupling model of 1961 for all waves that vary along the stream, with exact streaks. The card names this.
- *Hidden (1.1, open to a reply):* box length is not on the list for walls. The split sits at exactly kx = 0. In a longer box a motion with tiny kx is almost a streak but counts as a stranger, so settling with length is not shown.
- *Hidden (1.6):* "the mean" that defines the kept set must be the true mean. The plane average at one moment is always slightly twisted, and by the card's own rule nothing but the mean is then kept. No averaging window is given.
- *Broken assumption:* partners can be swapped whatever their sizes. *Worth another look if* swapping leaves the common shift intact, by derivation.

**R2.** The claim "long waves do no false damage" holds only with nothing else present. Waves ride a stranger's carrier; the streak rides its own. They slide apart at a rate that does not depend on size.
- *Error in the card:* it says scrambling vanishes where K has no gradient. Its formula gives 1/T = 0, so T and the random step become **infinite**. At weak shear the scrambling grows like 1/S.
- One T serves the whole depth, so the steep wall region sets the clock at the centre. "Factor 1" sets the strength directly: a chosen number, listed honestly.
- *Worth another look if* the clock is local and finite and streak and waves share their carrier.

**R3.** Possible averages fail, as the card feared: the memory of past loss goes on draining an energy that is already zero. Its integral can also be infinite (card's own point; I agree). *Worth another look if* a loss of identity is derived; that leads back to R1.

**R4.** Energy is exact for any set Q. The card says uniform carrying is "as in Navier-Stokes". That is true for a strictly uniform speed, false for long swirls. Tilt rate depends on direction only and a long swirl lives long, so long swirls are in Q.
They then carry the small waves outside Q but not those inside Q.
- *Hidden (open to a reply):* "energy passing through w per time" is undefined: gross or net, over which window. Gross exchange also contains mere carrying, so the border itself may depend on it.
- *Another name:* with Q empty it is the full equations. By the card's own estimate that may be most of the flow.
- *Broken assumption:* "tilted faster than it lives" may be judged wave by wave, blind to the partner's size. *Worth another look if* the rule keeps carrying whole.

**Core: PARKED.** R1 and R2 fail for the same reason, but they are two versions of strangers. R4 fails in a similar way without using strangers. So I count two failures of this claim, not three; another judge could count three. Missing: a form in which long and short tilted waves keep their acquaintance.

## Tancred
**TB.** *Main fault: the kick-back is counted twice.* Its exact claim 3 says that least squares makes stand-in places lose what children gain. That holds for a fixed list of samples, which is all the card checks. In motion the parent answers the kick.
- For real children that answer is already inside C. At a stand-in place the played-back remainder is unrelated to the past, pushes the parent, and the parent's answer adds energy: g<e.A> = -0.107 in my linear example. This is noise without a matching loss, the control that must fail.
- It put energy in for all 3000 random settings of the example, and the gap stays with 16 places exchanging energy (0.126 against 0.218; 0.079 against 0.146). The average law alone gives 0.2250, equal to the children.
- The example is linear. The general point is not: <e.A> = 0 needs a parent that ignores the kick.
- *Hidden (1.1, open to a reply):* a child's window is stretched by the parent's gradient (dk/dt = -A^T k). Any random gradient without mean stretches it for ever; in my test it was 4 times more oblong after about 1.1 gradient times. When and how a window is renewed is not said. The marks name this item. The time span for C and the playback are not listed either.
- *1.11:* "every place carried is the exact equations" is **wrong with two levels**. The child still feels only the window's mean gradient. On random fields that drops 0.86 of the parent-child term after plain carrying is removed (control with very long parents: 0.03). That is a size at one instant, not a mean transfer. Only one level holding everything is exact.
- *1.5:* the average stress is possible. At single moments the stand-in can have negative energy (66% of moments in a made-up sample; it shows only that it happens).
- *1.6, 1.12:* oblong windows without a rule for a mean that spirals. In a box without walls the two "plan" directions are a new choice.
- *Broken assumption:* a remainder uncorrelated with A in the record stays so when played back. *Worth another look if* the energy of the kick is taken from a named place by derivation.

**TA.** Same failure as R1 (random partners); the card concedes it. Near walls "turned at equal length" mixes the wall-normal direction or changes the wave length: not defined. *Worth another look if* carrying by long waves is common to all three members at each place.

**TC.** The wall claim is false as written: two curls remove both powers of y. Only strengths pointing along y survive, and those have no wall-normal spin, hence no streaks. Birth and death have no energy rule. *Worth another look if* wall shape, birth and death are derived.

**Core: PARKED.** Three forms fail for three different reasons.

## Leontine
**L1.** Energy, uniform carrying, walls and laminar flow hold; I checked energy with the wall-normal direction included, which the card did not. Long carriers above 2M are dropped for all small waves alike, so 1.3 holds without a zero-by-luck.
- *1.6, the kill:* the tile lies "along" and "across" and no rule says where that points if the mean spirals. It matters at every size: kept waves in equal sectors along x and z are 6 against 28 at M = 8 and 28 against 106 at M = 16. All waves of the same box: 789 against 782. It does not fade with M.
- *Fairness:* a full simulation in an oblong box also has axes, but there they settle away. Here they do so only when M covers the whole flow, and then the form **is** the full equations.
- *Hidden (open to a reply):* where the ladder sits. Adding tiles moves the ends by 2, never the position of L_0 between two doublings. M = 8 and shape 2 have no stated reason.
- *Another name:* a thinned simulation of the full equations. There is no stand-in, so form and bare version are identical, and section 2's "better than bare" can never be met. Nearest published kin: the log-lattice channel, whose slope failed.
- *Worth another look if* the direction rule is written and the seam fault in (b) is answered.

**L2.** The neighbour's record is given in advance, so it pushes and does not feel the answer; the card concedes that energy does not balance. The stress must add up at every height, but one unknown meets only the average over a doubling. Tile shape stays free.
Smaller neighbours also need the record at later times than now. *Worth another look if* the neighbours answer.

**Core: PARKED.** Missing: a form in which copies in step do not weaken the hand-over between sizes.

## (a) Cost on one count
Common count: plane 2 pi by pi half-gaps, 97 heights, 50 h/u_tau (10 to settle), step 0.25 wall units, 3 stages, about 530 operations per point and stage, 1e9 per second.
**Full equations: 14 (coarse net) to 31 (fine net), central 21 core hours.** The three cards brought to this count give 9, 22 and 28 (from 15, 55, 71): they agree within about 3. Rosalind states no plane; I assumed this one. Leontine's plane is 4 times larger with a quarter of the averaging, so equal sampling.

| Form | Core hours at 180 | Range (÷3, x3) | Growth p | Rating |
|---|---|---|---|---|
| Full equations | 21 | 7 to 62 | 3.5 to 4 | can't pass; stop undecided |
| R1, M = 8 / 16 | 320 / 1400 | 105 to 4200 | same | **stop, robust** |
| R2, M = 8, no smaller step | 195 | 65 to 585 | same | **stop, robust**; the card's 40 times smaller step isn't needed for this |
| R3 (200 draws, count weak) | 8000 | 2700 up | same | **stop, robust** |
| R4, one run / Q found three times | 41 / 124 | 14 to 370 | same | can't pass; stop undecided for one run, robust for three |
| TA, same averaging / shared by draws | 160 / 40 | 53 to 480 / 13 to 120 | 2 | stop robust / undecided |
| TB | 3 to 9 (3 or 8 children) | 1 to 26 | just above 2 | **between, robust** |
| TC | 250 | 83 to 750 | 2 or more | **stop, robust** |
| L1, M = 8 / 12 / 16 | 11 / 19 / 35 | 3.5 to 104 | just above 2 | between; stop undecided |

**Survives a factor of 3:** (1) nothing passes: at p = 2 the line allows 0.01 core hours, and the cheapest form is about 300 times above it. (2) R1, R2, R3 and TC cost more than the full equations. (3) TB is cheaper than the full equations on equal terms, by about 5.
**Does not survive:** whether the full equations, R4 or L1 at M = 12 to 16 are above 30; whether L1 at M = 8 saves anything at 180.

## (b) Tancred's limit: correct at second order, and slightly stronger than stated
Let a carried wave k stand for n_k real ones and feel strength g_k in a trio that holds T real trios. Right kick: g_k² = T/n_k. Right loss through p: g_k g_p = T/n_k. Together g_k = g_p for every pair, so all n are equal. **Energy need not be asked for at all.** With energy kept, one strength is off by up to the ratio of the n.
Assumptions: first kick only, unrelated waves, waves of a cell alike, one fixed strength per trio, kick and loss through the same trio, both loss routes mattering, and each trio standing for all T.
It says nothing about long memory, or about forms where kick and loss use different partners.
**It hits the ladder.** Inside one tile the thinning is equal: harmless. Between tiles n jumps by 4. The push from large to small is then about 1/4 of the right one, while the smaller swirls' loss through the large ones is right. In words: a big tile forces four small ones separately, and copies in step keep only the common part.
The factor tends to 1/4, not to 1, as M grows. So "errors fall as 1/M" is **false for this term**; more waves per tile only move the edge until it leaves the flow. How much this shifts the mean flow I did not compute.

## (c) Rosalind's two arguments
1. *Conservation can't supply the dropped part:* **correct.** Every law listed is met by N = 0, and by any multiple of a valid N, so size is never fixed. It covers conservation laws only. That N is quadratic, and equals the exact term when all is kept, are exact facts that N = 0 does not meet. "So the time must come from carried motion" does not follow: the exact response equation and viscosity also give times.
2. *Only separate wave lengths survive:* **correct in a narrower case.** Smooth is not enough, since a smooth function can be zero on a stretch; it must be analytic. For steady or periodic streaks, finite viscosity and finite depth it is, piece by piece, and viscosity makes it negative at large kx, so zeros are separate. For chaotic streaks it is plausible, not shown.
   **It fails where she uses it:** in a layer with no size of its own, growth(a kx) = a growth(kx), so if one length is neutral, all are. The reading that this explains the wrong slope is unsupported; the published slope is also nearer with one wave (0.53) than with all (0.71 to 0.77).
   *Donors and receivers:* right, except that all exchanges could also be zero.

## (d) What the three share
**The shared fault:** the absent motion does not take part the way the present motion does. A real swirl is carried with its neighbours, takes, and gives back to the same partner that answers. Strangers and lots keep give and take but lose the common carrying. Windows and the single tile keep carrying but push without paying. The ladder keeps both but counts a push for four as a push for one.
Each form becomes right only as its choice (M, children, waves per tile) makes the stand-in idle, that is, as it turns into the full equations. None has a small quantity that says how soon.
- *Fact about a class:* unequal thinning with the same trio for kick and loss is always wrong at second order (b). Replayed noise that the parent can answer always needs its energy accounted for.
- *Only about these forms:* long-carrier scrambling. The full equations and the ladder don't have it.
- *Fact about this budget, not about physics:* anything that follows unsteady motion from wall to wall down to viscosity needs steps and heights that each grow about with speed, so p is about 2 or more. The line then allows about 3400 operations per height and stage, a handful of waves. A factor of 3 changes nothing.

**An inventor would have to avoid:** partners swapped without regard to size; carrying some small waves and not others; a push whose energy is not taken from a named place; different thinning for different sizes inside one trio; a clock taken from a global average or one that becomes infinite; a kept set that jumps when the mean turns slightly; "converges to the full equations" as the only reason to trust it; time-stepping the full depth at every speed.

## Controls and limits of this test
- Behaved as they should: exact equations at 1.3; unsymmetric signs, foreign full exchange, one-sided dropping and one-way loss at 1.4; equal thinning in (b); very long parents and the average law alone for TB. Other controls named in 1.5 to 1.12 were judged by reading, not run.
- **Would line 1.3 kill something that works?** The restricted model with all its waves should fail it like R4. It keeps turbulence alive but has the wrong slope, so I left the line as it is.
- From cards or by argument only: helicity; TA's energy (my algebra agrees, card's code not rerun); y³ at walls; R3's energy and walls; TB with rotation. Not checked: anything in motion, whether any form stays turbulent, papers cited, the p table of the marks, R4's share of Q. Costs are counts, not timings.
- Open to one reply each: the items marked "open to a reply". None of them carries a verdict.
