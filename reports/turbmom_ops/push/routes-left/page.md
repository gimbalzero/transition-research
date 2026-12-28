# What would a theory of eddies have to know? (Ortrun, 28 December 2026)
**JUDGED (Kunigard, [report](../../judge/push_routes_left_audit.md), whose wordings bind): NOT UPHELD as a map of open routes. The algebra of sections 1 and 2 stands, with limits. Routes 1, 2 and 4 are closed or finished. The odds are a feeling and aren't quoted; "290 hours" mixes two nets (recount: .4 to 24 a step, itself not measured).**
**HINT, unjudged.** Coordinator's note on the question in section 4: until the owner says otherwise the stricter rule of 24 and 26 December holds: no number of our own simulations enters an equation.
Read at f91d6053. **One hand, unjudged.** Judge reports are `judge/push_*`. Own check: `check.py`, `check.log`.

## 1. Must pairs fail on carrying? No
**PROVED.** Uniform ride V(t), flow alike along the wall: in an average at *one* time the phases give exp(-i(k+p+q).int V) = 1. R and one-time trio averages don't change, so *any* rule T = Phi[R,U] passes, without a choice. In print: [Kraichnan 1972](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/testfield-model-for-inhomogeneous-turbulence/695078F03873A65A12A2400C4F3EF74A), for shear and walls (its invariance, possible averages and one matched number: `possible-averages/prior_art_before.md`).

**What fails (JUDGED)**
- Rules that see only a trio's own two-time averages (`pairs_high_speed`).
- Copies with one frozen scalar coupling per trio: pairs alone, harmless ride, exact first slope: any two (`followed_swirls`).

**Only experience:** that every *slow, finite* ride with its strain costs a choice.

**Collisions**
- *All exact demands + a closed form:* **yes, in a class.** A rule for all nets with a power series, right for linear motion, that lets a passive swirl count as mean flow, has the exact series at every order (JUDGED, `between_nets`; no means; settled rules lie outside).
- *Nothing fitted + affordable:* no theorem. The full simulation fails only on cost: 14 to 31 core hours at Re_tau 180, power 3.3 (counts, `few-and-rest`).
- *No unforced choice + stopping anywhere:* in practice. Near a wall nothing is small (JUDGED, `spread_of_paths`), so nothing says where to stop.

## 2. What must be carried
- **Uniform ride:** nothing beyond R and U.
- **Finite rides:** how far a trio's places drift *apart*. PROVED for given displacements xi:

      k.xi1 + p.xi2 + q.xi3 = k.(xi1-xi3) + p.(xi2-xi3)

  A common ride drops out; a rider of wave d harms as d², no dividing size. Strain isn't covered.
- **Smallest candidate (HINT):** one more pair average, F = <u xi>, velocity with displacement. A box version has [no adjustable constant](https://arxiv.org/abs/0712.2496). Joint trio memory is enough, not shown necessary.

**Small to carry, dear to use** (Re_tau 180, 288 waves, 64 motions):

| | numbers | core hours |
|---|---|---|
| R, F used leg by leg | 4e6 | 11 to 55 |
| on the whole trio | 3.5e13 | 290 per age step |

Assumed: 1e9 operations a second, 30 a number; 2e6 wave trios x 260³; leg by leg = three pair sums at .12 to .61 h, 30 turns. It is cheap *because* it drops what legs share: an unforced step.

## 3. Routes still open

| | 1. One-time pairs + F | 2. One partner, any number of times | 3. Moving border | 4. Next order at fixed places |
|---|---|---|---|---|
| **Claim** | A trio forgets only as its places drift apart and pressure mixes it | A trio meets only one disturber more than twice | Solved averages can stand in for all beyond a border well above the smallest swirls | Dressing each meeting once is enough |
| **Forced by** | the ride. *Not:* age shape, F's closure, leg by leg | the sum over repeats. *Missing:* partner's payment | exact equations. *Not:* the stand-in | the expansion. *Not:* its end |
| **First test** | sheared free-slip net, 20 waves, three new viscosities, with streak, against draws | same net, twins, given ride | model shear flow, Re 400, 900; bare cut first | size 4 flow, twins |
| **Dead if** | negative average, or stress miss above pairs' in 2 of 3 cells | closes under half the flow-twin gap, or stress grows faster than V^.3 | needs over half the bare cut's numbers for 2% in stress | gap not halved |
| **Test cost (GUESS)** | days of paper, 2 h | 20 h | 10 h | running |
| **Wall, 180** | 11 to 55 h | uncounted | .8 to 4.8 h; 250 to 1500 at 1000 | 1e12 too dear |
| **Odds: test / goal (GUESS)** | 25% / <1% | 15% / <1% | 25% / 0 | 15% / 0 |

**Record checked.** 1: `possible-averages/report.md` (set aside for the matched number, untested); no displacement form with shear found in `push/`. 2: `budget-first/page.md` C, `rivals/brief.md` (running). 3: `few-and-rest/page.md`, `free-swirls/report.md`. 4: `three-swirl-answer`, `dressed-coupling`.

**Drop 4, though we like it:** at fixed places harmless n-swirl averages need the rule for n+1 (HINT, Ingrith), so the ride always sits one order up. Finish it as a yardstick.

*Route 1's dangers:* the box version's constant for ink is about half the measured one (our prior-art page); and it must show how it keeps *whole* memory, or rule 11 bars it.

## 4. Can the goal be reached?
**Impossible: not shown.** **By a short closure, right on every row: I don't believe it** (GUESS, under 1 in 200). Exactness everywhere gives back the whole series; anything shorter has an error nothing small controls, and rings, rides and strain weigh differently in each flow.

**Relax one demand: allow *one* pure number, matched once to our own converged solution of the exact equations in round box turbulence, no experiment.** `goal.md` calls that fitted. It buys the shut-out class: rides, possible averages, walls. It could also fill the hole where form B sets a number to 1 (JUDGED, `trio_memory`). It doesn't buy every row.

*Settle first:* `goal.md` counts a number *itself* computed from the equations, on a problem without parameters, as derived. My brief forbids any from our simulations. Which holds?

## 5. What I think we have wrong
**"A form that fails an exact demand is out."** In the class above every short form fails one, so the table can only say "none". Rank breaches by size in a flow. Ride first: in a small model flow stress x 2.6, then V^.96 (JUDGED, `pairs_ride_tests`). Exact first slope later: a sudden start isn't a steady channel (GUESS). We held to the slope and shut out closures that ride.

**Not checked:** papers beyond search summaries; F with shear or walls, or on paths that change height; strain; any cost by a run.
