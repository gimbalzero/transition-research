# Follow the few, average the settled: is there a joint? (Rotraud, 28 December 2026)
Read at 3ddabf3a, rule 11 at 611cb4e6.
**HINT: one hand, unjudged.** By hand, plus a screen-grade look at the *true* model flow. No candidate was solved.

## In six lines
1. **Given the whole history of q, a settled rest has no spread, so there is nothing to average.** Its mean is the rest itself, and computing it is the full simulation.
2. Mean push, drain and random force appear only if part of q's history is thrown away. That is large-eddy simulation (LES).
3. **Settled isn't small.** At the settling border the rest's push on itself is about as strong as viscosity (table).
4. The moving border does make every choice harmless, but with *any* stand-in, none included. It rescues the answer and leaves the theory idle.
5. Cost at 180: rest computed, no saving. Rest averaged, perhaps 4 to 25 times cheaper than a full simulation, as an LES.
6. It isn't one equation for the momentum carried. It is a simulation with fewer unknowns.

## 1. Exact, given q
B is swirl on swirl, F the whole right side, r the rest, m and C the rest's mean and spread over different starts, all under the same prescribed q.

    dm/dt = [F(q+m) + <B(c,c)>]_r        dC/dt = L_rr[q+m] C + C L_rr^H + trios of c

- **Settled.** Where lambda < 0, small spreads die and C = 0. The first line is then the rest's own full equation. *An expansion in the spread has one term.*
- **Assumed, in words:** *a given history of q allows only one lasting rest.* lambda < 0 shows this only for nearby rests. Beyond that there are copy tests at two viscosities, one start each.
- **Then exactly:** p = P[q's past], and dq/dt = [F(q + P[q])]_q. This is closed, with whole memory, no number and no random force. But the only known way to evaluate P is to compute the rest.
- **Whatever the sign of lambda:** if q is the flow's *own* path, dq/dt is known, so the rest's push on q is known too, without spread.
- **Fading.** By Irmlind's rates the rest's start fades to 1% in about 280 to 380 time units.
- **Error.** If the rest's equation is wrong by e, and disturbances fade as M exp(-|l|t), then |dp| <= M max|e| / |l|. This is unbounded at the border itself, so one must go beyond it. That *averages* of the coupled flow err in the same order is a further assumption (they answer smoothly).

**How large is the neglected self-push?** True flow, Irmlind's net and programs, waves followed by smallest |k| (`selfpush.py`). Lines written first: at the settling border, below 0.3 my objection falls, above 1 it stands.

| Re | followed (share of all numbers) | self-push / viscosity | q's stirring of the rest's own motion / viscosity |
|---|---|---|---|
| 400, two starts | 58, settling (1.0%) | 1.19, 1.31 | 2.5, 2.7 |
| | 246 (4.3%) | .49, .52 | 2.2, 2.3 |
| | 500 (8.7%) | .28, .28 | 1.9, 2.0 |
| 600 | 82, settling (.7%) | .95 | 2.7 |
| | 656 (5.9%) | .19 | 2.0 |
| 900 | 122, settling (.5%) | 1.54 | 3.2 |
| | 982 (4.0%) | .33 | 2.3 |

- It stands at Re 400 and 900; Re 600 (.95) is just between the lines. "Small" needs about twice the wave number of "settled", and eight times the numbers.
- Even then the rest isn't slaved instant by instant: q stirs it at twice the rate of viscosity.
- At high speed, by Kolmogorov's sizes, the ratio is about (k eta)^(-4/3): 8.5 at k eta = .2. That is an estimate, and too high where energy falls off steeply.

## 2. Forms
**A. Rest linear around q.** dp/dt = [F(q+p) - B(p,p)]_r, with q getting the full push. *Claim:* that push doesn't matter.
**B. Rest averaged over places.** Each followed swirl gets a loss with memory and a force from the rest's pair averages, which are solved too. *Claim:* the rest's swirls are strangers to each other and to the details of q.
**C. Expansion in the self-push.** p = p0 + p1 + ..., with p0 from A, p1 driven by B(p0,p0), and so on. The error after n steps is of order (self-push/viscosity)^(n+1), so it is no help at the settling border.
*Tried and idle:* a pair closure driven by q's whole history. With no spread it does nothing.

| | A | B | C |
|---|---|---|---|
| Energy | exact: whole trios dropped | on average, if loss and force share one source | only to the order kept |
| Ride (uniform: exact in all) | slow one cured: followed riders keep all their trios; rest on rest is dropped whole | only if the averages travel with q; rest on rest stays a fault | as A at first |
| Possible averages | yes, a real field | if the force is a real one | yes |
| No-slip wall, y^3 | by the field, if shapes across the gap keep no slip | must be built into the force | as A |
| Laminar | exact | yes, if the rest's strength is solved | exact |
| Fed by the mean, rotation | exact | exact in the linear part | exact |

**Choices.** *Nothing forces:* ranking by |k|, a sharp split, following all plane averages (Irmlind's ranking doesn't), and in B strangers, one clock, and how local the averages are. *Forced:* the sign of lambda, which on a finite net doesn't depend on the measure. *Numerical:* border, grid, step, last age. In the limit no pure number is left, and all three become the full equations.
**PARKED, D:** follow q everywhere but the rest only in some places, and give the others the same average push. This is Tancred's windows. New here: a child's start is forgotten. Missing: why places with different q may share a push.

## 3. What it is
| Relative | Same | Different | Known trouble |
|---|---|---|---|
| LES, dynamic or structure-based | B is one | averages solved, not fitted; border meant to go to the limit | like-sized swirls across the border |
| Quasilinear, restricted | A drops rest on rest | follows only what is uniform along the stream | slope constant .71 to .77 |
| Generalised quasilinear | nearest to A | also drops q on q feeding the rest, which A keeps | friction 7 to 15% too high (`large-exact/prior_art.md`) |
| Stochastic structural, GCE2 | mean plus spread | the spread dies here | [in print](https://arxiv.org/html/2303.07204v4): with a large cutoff the high modes may be stable and "(incorrectly) not have any energy" |
| Approximate inertial manifolds | C | keeps memory | gain over plain simulation disputed |

**New:** I found nothing I'd claim. The border by sign is [published for Couette flow](https://arxiv.org/abs/2103.14854). Line 1 looks elementary.
**Does the set grow?** Yes. The settling border sits at a fixed multiple of the smallest swirls, so "few" is a fixed share, not a fixed number. By my count it grows as about Re_tau^2.3, and cost as Re_tau^3.3. In a channel a layer at the wall follows from the flow above only if [thinner than about 30 wall units](https://arxiv.org/abs/2111.12004).
**Different from what we tried?** Only the border: it has a reason (a sign) and is a limit. The missing piece is the same, what like-sized swirls do to each other across it. I found nothing that lifts Hortense's or Imogen's findings.

## 4. Count
Severin's count: plane 2 pi x pi, 50 h/u_tau, step .25 wall units, 530 operations per point and stage, 1e9 a second. Numbers: waves with k eta below a border, eta+ = max(1.5, (.4 y+)^(1/4)), a textbook size used for cost only (`count.py`). Nothing timed; good to a factor of 3 at best.

| Core hours | 180 | 1000 | 5000 |
|---|---|---|---|
| Full simulation, k eta < 1.5 (1.3e6, 7.5e7, 3.1e9 numbers per component) | 21 (Severin 14 to 31) | 6 600 | 1.4 million |
| Forms A, C: rest computed | 21 or more | same | same |
| Pair averages of the rest given q | 27 TB: out | out | out |
| Form B, k eta < .2 (3.1e3, 1.8e5, 7.4e6) | .05 | 16 | 3 300 |
| Form B, only lengths along the stream cut, at 130 wall units | 1 | 320 | 67 000 |
| Form B at three borders, x1, x1.5, x2.25 | .8 to 4.8 | 250 to 1 500 | 52 000 to 320 000 |

- B's rows leave out the averages' own cost; the first is optimistic near a wall.
- **Given q's history, it is not cheaper than a full simulation at 180.** B is under the 30-hour line, but its growth power, about 3.3, has no allowed cost in the marks' table (none at 3).

## 5. Cheapest test
Irmlind's net, Re 400 and 900. Compare **A**, **B**, a **bare cut** (no rest) and the full net, for swirl energy and the stress's share, at 60 to 4000 followed numbers.
*Fix first:* full-net error bars from two starts; run length; B written out completely; one ordinary LES rule as rival; a 2% line.
- **Kills B:** it doesn't reach 2% with at least twice fewer followed numbers than the bare cut.
- **Kills A as physics:** still off by more than 2% where the self-push is below 0.3.
- **Kills the core:** two different lasting rests under one history of q (ten far-apart starts).

Do the bare cut first; if it settles as early as anything else, stop.

## 6. Worth
As the equation we look for, I see no route from here. As a yardstick, yes: P[q] defines cleanly "what the rest does". **Weakest point:** everything at high Re is estimate, and my table is one flow without no-slip walls.

**Not checked:** lambda for A's own linear motion (around q, not q+p); walls; longer runs. Mine lasted 40 to 200 units, and the rest's energy share differs from Irmlind's by up to .19. A first Re 900 run (seed 1, step .1) blew up; seed 2 at step .05 replaced it.
**Ours, searched:** large-eddy, synchroni-, nudging, inertial manifold, slaved, quasilinear, Mori, superparam-. Hits: F4, `large-exact`, Tancred, Leontine, scout 12-18 (GQL "no saving", Mori-Zwanzig).
**Sources.** *GCE2 page, queried through a reader:* [Nivarti et al.](https://arxiv.org/html/2303.07204v4). *Abstracts only, same way:* [Couette synchronisation](https://arxiv.org/abs/2103.14854), [Wang & Zaki](https://arxiv.org/abs/2111.12004), [Hernandez et al.](https://arxiv.org/abs/2108.12395), [Yang & Griffin](https://arxiv.org/abs/2010.15307) (boundary-layer cost powers: 2.91 full, 2.72 LES). *Search summary only:* k eta = .2 ([box](https://arxiv.org/abs/1905.05860), [channel, as cited by others](https://arxiv.org/abs/2407.13081)); Mori-Zwanzig LES [1](https://arxiv.org/abs/1611.03311), [2](https://arxiv.org/abs/1611.02143), which assume a finite memory; inertial manifolds.
**Files:** `selfpush.py`, `sp400.log`, `sp400b.log`, `sp600.log`, `sp900.log`, `count.py`, `count.log`; `net.py`, `net2.py`, `run.py` are Irmlind's, unchanged.

---
## Lab book entry
### Follow the few, average the settled (Rotraud, 28 December 2026)
**Question.** Can the swirls that carry be followed whole, and what they settle be treated by averages given their history, with the border as a numerical limit?
**Reasoning.** Given q's history and lambda < 0, dC/dt = L C + C L^H + ... leaves C = 0. The mean of the rest then obeys the rest's full equation. A drain and a random force need part of the history forgotten.
**Outcome.** No joint that saves work without becoming LES. In the true model flow the rest's self-push over viscosity is .95 to 1.5 at the settling border, and falls to about .3 at twice the wave number.
**Label.** HINT, one hand, unjudged; numbers screen-grade.
**What broke.** "Settled, so averages will do." Also "a limit makes the choices harmless, so the theory is sound": any stand-in has the same limit.
**What it taught.** (1) Settled and small are two borders. (2) Averages given the whole history cost more than the motion itself. (3) A border that must follow the smallest swirls grows with speed almost like a full simulation.
