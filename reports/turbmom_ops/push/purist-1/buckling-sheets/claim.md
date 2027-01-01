# The sheets of a shear flow buckle: what feeds the roll (Vivienne, 1 January 2027)
**Claim and numbers, pushed before any run. Judged: sound with limits (Tatiana, [gate](../../../judge/purist_1_buckling_sheets_gate.md)); C9's changes are in.** Asked by Ada: the loop of mean shear, roll, streak and small swirls; what feeds the roll?

## The claim in words
**Shear squeezes swirls flat: they push harder along a sheet of the shear than across it. A sheet under such a push buckles. The ripple is the streak, its motion is the roll, so the small swirls feed the roll.**

## By hand
Mean flow U = S (y - eta(z,t)): sheets of equal speed, displaced by eta. Streak a = -S eta, roll v. Both depend on z only, so there is no pressure and no self-advection.
1. *Exact:* eta_t = v - (1/S) d/dz of the swirls' pull along x + nu eta_zz; v_t = -d/dz `<v'w'>` + nu v_zz. (Viscosity added, C9; the worked number has none.)
2. *Exact for swirls much smaller than the ripple, if it is slow beside their memory:* shear plus streak is one shear, turned by eta_z. So the swirls are those of plain shear, turned with it, whatever they do to each other: **no closure.** With N = `<v'^2>` - `<w'^2>` of the plain shear flow, `<v'w'>` = -N eta_z for a small ripple.
3. So **eta_tt = N eta_zz.** N is the tension of a string. N > 0: waves. **N < 0: buckling, at the rate**

       sigma = k sqrt( <w'^2> - <v'^2> )        k the ripple's wave number; the shear itself drops out

4. Next order in k: pull along x, tau = -`<u'v'>`, and the lag of the swirls behind a moving sheet, `<v'w'>` = C v_z:  **sigma = k sqrt(-N) + k^2 (C - tau/S)/2, and with viscosity also - nu k^2.**

Step 2 says "whatever they do to each other". **It would hold for real turbulence wherever swirls much smaller than the ripple settle, which shear without walls doesn't do** (C9). Conditions, from the judge: a ripple slow beside the swirls' memory, one settled state whatever the direction of the shear, stirring with no preferred direction across the stream, no effect of box or walls. In the 3:2:1 box N is negative (-.085) only without the waves (0,0,n); with them it is about 0.

## The number, for the smallest flow
Small swirls born round with energy 1, moved by the local gradient (linear motion, exact), replaced by new ones at random with mean life T; replacement leaves the mean flow alone. K = k/S at birth energy 1. ([numbers.py.txt](numbers.py.txt), [numbers.txt](numbers.txt), [conv.txt](conv.txt))
| ST | energy | tau | N | C | predicted sigma/S |
|---|---|---|---|---|---|
| .5 | 1.065 | .131 | -.0907 | -.173 | .301 K - .152 K^2 |
| **1** | 1.245 | .244 | -.266 | -.449 | **.516 K - .347 K^2** |
| 2 (coarser) | 1.83 | .41 | -.64 | -1.10 | .80 K - .75 K^2 |

Checked inside the program: turning the shear gives `<v'w'>` = N g and `<u'w'>` = -tau g to four digits. Digits move by .0005 (first number) and .001 (second) with directions, ages and step.

**Lines for a blind run** (ST = 1, mean flow and swirls solved together, no small-ripple step taken for the swirls): with sigma/(S K) read at K = .05, .1, .2 and carried to K = 0: **.516 within 3%; slope -.35 within 20%.** At K = .1 the rate is .048. A miss in the first number kills step 2 or 3 as I have them; in the second, only step 4.

## What is known already
- *Searched in our ledger:* roll, loop, streak roll, normal stress, feeds; T0822, T1028 to T1031, T0450, T0414. Nobody here tried this. T1028: the pair closure leaves the longest roll too weak, and what feeds it isn't known; this is a candidate. T0416 (rolls grow by lift-up) is the other half of the loop.
- *Published (corrected after a proper reading, [prior_art.md](prior_art.md)):* **mechanism and leading rate are in print**, the rate with closure constants in place of `<w'^2>` - `<v'^2>` (Elperin, Kleeorin and Rogachevskii 2003). Ours is the form without a closure, and the turn at any height of ripple.

## What it can't say
- **At what strength the loop holds itself.** A linear rate has no strength in it. It says where the roll's energy comes from and when growth starts.
- Ripples as narrow as the swirls. The top of the curve (K about .7) lies there, so I don't read it.
- Streaks that vary along the stream; walls; how the swirls are kept up.
- The blind run tests the algebra and the slow-ripple step for stand-in swirls. It can't test step 2 in real turbulence; that takes a sheared box much wider than its swirls and a judged plan.

## Free choices (rule 11)
| Choice | What forces it |
|---|---|
| ripple uniform along x and y | nothing: the smallest ripple that has a streak and a roll |
| swirls born round, random life with mean T, ST = 1 | nothing. Only for the worked number; steps 1 to 3 don't use them |
| the lines | nothing |

## Next, if it holds
Large ripples: with the turned shear the same step gives the force at any height of ripple, v_t = d/dz [ N(Gam) eta_z / (1 + eta_z^2) ]. There a strength could come out, and the question is what makes N vanish or the sheet stop.
