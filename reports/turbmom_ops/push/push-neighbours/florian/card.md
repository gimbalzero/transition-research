# Neighbours that give shear back (Florian, 2026-12-26; paper and made-up bursts on a line; unjudged; commit f3550db8)
checks.py / checks.log, 40 s. No flow solved, no slope or friction computed. Marks: **exact**, **assumed**, **guessed**.

**Answer in five lines**
1. Overlapping bursts do reload each other, without viscosity: a burst doesn't destroy shear, it pushes it to its two ends, and whoever overlaps an end finds it there. (exact)
2. The balance doesn't fix how often or how high they come. For *every* rising mean profile there is a population of bursts that meets all accounts. (exact, construction in 2.3)
3. How neighbours are arranged matters only within a bound: against bursts that come independently of the shear, clever timing can at most **double** the stress of the same bursts. (exact in uniform mean shear, any overlap)
4. What stays open is how soon a burst has successors: seeds left per burst, and the tilt a seed needs to ripen. Eaten shear can't supply it; it only slows the clock.
5. So: the accounts leave a function open. A population that breeds closes the count, **up to its breeding law**. If that law is crushed into the simplest case, one number h* is left: patches wiped per unit of tilt. It is swirl on swirl again.

## 1. The mechanism, drawn
Column at one place along the wall: V(y,t) = U + û, shear s = dV/dy. One burst on a patch from y0-l/2 to y0+l/2:

    Φ(y) = - ∫ [uv] dt >= 0, zero at the ends        ΔV = Φ'        Δs = Φ''                             exact

    before   | / / / / / / |        after emptying   |_ _ _ _ _ _|        shear found inside is gone; two steps stand at the ends,
             uniform shear S                         ^ step S l/2 ^        S l/2 each: ∫Φ'' dy = 0, ∫ y Φ'' dy = 0, ∫ y² Φ'' dy = 2∫Φ > 0

- **Who:** the burst itself. **Where:** at its ends. **When:** at once. **Sign:** same as the shear eaten, sum kept, centre kept, spread larger. A burst *spreads* shear; it neither makes nor destroys any. (exact, no viscosity)
- **To whom:** only to a burst that overlaps an end. Bursts at the same places for ever find 1.000 of the mean shear the first time and 0 the second (check 2). Bricks (two rows shifted by half) find 1.5 times the mean shear, for ever, with no viscosity.
- **Where shear comes from first:** the push is equal at every height and makes none. The wall holds the fluid back; there shear is born, and bursts hand it inwards until it meets the other wall's, of the other sign. (exact between plane walls; an old picture: Taylor, Lighthill)
- In a layer of constant stress each height gets as much shear as it gives, from below and from above.

**Osric's (2)**, viscous reloading caps the stress, holds for isolated bursts and not here. With small viscosity (0.002 U' l²), same places: 0.28 of the mean shear found; overlapping at random, same rate: 1.00.

## 2. What the accounts can and can't fix
### 2.1 The shear account holds nothing new (exact)
Per plan area, t = mean of ΣΦ / T:  t'' + nu U''' = 0. This is the momentum equation G + nu U'' + t' = 0, differentiated once. It has *less* in it: G is lost. One condition per height; a population n(l, y0) has a value for every height *and* size.
### 2.2 The energy account: how much shear is found (exact)
Follow ½û² through one burst (½∫(û+Φ')² - ½∫û²), sum over a long time T, steady:

    Σ ∫ (s_found - U') Φ dy  =  ½ Σ ∫ Φ'² dy  -  nu T <∫ (dû/dy)² dy>                                                    (E)

Valid for any overlap, any profile U(y), emptied fully or not. (Between bursts the mean stress adds -∫û t' dy, zero on average.) It is Osric's F1 with "before" and "after" kept apart. In words: **weighted with what it moves, a burst finds more than the mean shear, by half the steps it leaves, less viscosity's part. No arrangement enters.**

Now let a burst take a share a of what is there, ΔV = a (V_patch mean - V), 0 < a <= 1, and put S = 12∫yV dy / l³ (the shear found, weighted across the patch; S for uniform shear). Then ∫Φ = a S l³/12 and the energy taken is

    W = a(2-a) ½∫(V - V_mean)² dy  >=  a(2-a) S² l³/24                                    (Cauchy-Schwarz)
    uniform U':   Σ W <= U' Σ ∫Φ     =>    <S²> <= 2U'<S>/(2-a)    =>    η = <S>/U' <= 2/(2-a) <= 2                        (B)

Averages weighted by l³. Three uses:
- **Osric's S0 < 2U' survives overlap** as an average over bursts, not for each single burst.
- **The ceiling S² l³/24 doesn't.** It needs uniform shear before the burst. Over the same velocity difference ΔV a patch can hold up to ΔV² l/8, *three times* as much, when all shear sits in one step in the middle (V rising). Bricks reach this.
- **Strangers:** if times and places don't depend on the shear, the average shear found *is* the mean shear: η = 1. So

      t = a η D U',   D(y) = Σ over sizes of n l³/12 (uniform shear),   η = 1 for strangers, never above 2/(2-a)              (T)

  Neighbours who time their bursts well at most double the stress of the same population. At given stress and given rate per unit shear, that moves a log slope by at most the root of 2. There is no lower bound: same places, no viscosity, η = 0.

| Made-up population, uniform mean shear (check 2) | η | account (E), should be 1 |
|---|---|---|
| bricks | 1.501 (paper 3/2) | 1.000000 |
| strangers, two seeds; sizes 1/4 to 1 mixed | 1.000, 1.000; 1.000 | 1.000000 |
| strangers, half emptied (bound 4/3) | 0.997 | 1.000000 |
| always where most shear lies | 1.77 | 1.000000 |

*Also exact:* bursts of fixed strength that don't know the shear can't be steady without viscosity: the left side of (E) averages to zero, the right is positive. "Each eats what it finds" is needed.
### 2.3 They leave rate and size open (exact, by construction)
- *One pair of numbers:* bricks of any size l and any period th stand steadily in the same shear, t = U' l²/(4 th) (check 3: three sizes). Nothing links th to 1/U'.
- *A whole function:* give any U' > 0 and the t it needs. Strangers with n l³/12 = t/U' at every height, l small against the distance over which U' changes, meet momentum, (E) and (B). (exact as l -> 0)
- *Why no further account of this kind helps:* write down **any** law for the next burst, given V. The column then obeys every account of V by itself. Accounts of V follow from the law; they can't pick it. The missing law is about swirls, not about V.
- *Uniform shear without walls:* no steady size exists at all. If u(x,t) solves the inviscid equations beside the shear S y, so does λ u(x/λ, t). Only a wall, an edge or viscosity can stop l. (exact)
### 2.4 Eating is a clock, not a limit
By Osric's F2 a plane wave in uniform shear knows only its tilt q = ∫S dt. Suppose seeds ripen at a given tilt and never die otherwise, more than one per burst: their number grows for ever, however flat the shear. Eating delays; it can't bring successors down to one. (exact for that model) **Something must make seeds fail**, and that is forgetting.

## 3. Two forms that close the count
### Form 1. Breeding population (strangers)
*In words:* a burst leaves seeds; a seed ripens by tilting; if another burst overlaps its patch first, it is wiped. **Neighbours both reload and kill.** (assumed: wiping is complete, bursts come independently)

    n(l,y) = ∫∫ K(l,y | l',y') P(l,y) n(l',y') dl' dy'            K: seeds on patch (l,y) from a burst at (l',y')            (1a)
    P = exp( - h q / S ),   h(l,y) = ∫∫ over overlapping patches n dl' dy'                                                   (1b)
    G + nu U'' + t' = 0,    t = Σ of Φ[found shear] over n,   η = 1                                                          (1c)
    fits between the walls; V = 0 there; no seeds below the viscous size

- **Count.** Unknown: U' (one per height), n (one per height and size). Conditions: (1c), (1a). They match. (1a) says "one successor each" and fixes h per unit of shear; (1c) fixes the shear. *Given* K and q nothing is left over.
- **Smallest case**, one size l at each height, m seeds:  m exp(-hq/S) = 1, so

      h = h* S,   h* = ln m / q,   n = h/(2l),   t = η h* S² l²/24                                                          (1d)

  With l = β y and constant t this is the log law, slope constant β (η h*/24)^(1/2). β and h* both come out of K, if K is known.
- **Log law put in?** S ∝ 1/y needs only: t constant, viscosity and outer edge out of reach, K without a length. The last is a property of the inviscid equations (2.3), not a choice. l = β y in (1d) *is* a choice; in (1a) sizes compete and the wall cuts them. Whether (1a) then settles to one β I haven't shown.
- **Checks on a line** (check 4; m and q made up). Twice the q gives half the h exactly (0.461, 0.230). For strangers with the clock on the mean shear, h* >= (1-1/m)/q is exact; ln m/q holds only for chance in time and is up to half too high here (0.69 against 0.46).
  Clock on the shear *in the patch*: η rises to 1.26 to 1.55, inside (B). **Where the seeds land matters:** anywhere, h* 0.48 and stress 0.028; within one l of the parent, 0.72 and 0.043 (units (U' l)²). So "one number" is short for a law K. That is (1b)'s independence failing by half.
### Form 2. Column with leftover swirl (built from energy, not from counting)
Each patch I carries swirl energy e_I. V is followed as real motion on one line; no independence assumed.

    between bursts   dV/dt = G + nu V'',     de_I/dt = 2 g S_I e_I - (viscous loss)
    burst of I when  e_I = W_I = ½∫(V - V_mean)² dy :     V -> V_mean on I;   e_J of all overlapping J -> their share of f W_I
    named drain      (1-f) W_I goes to smaller swirls and is lost;    steady: Σ(1-f)W + viscous loss = work of the mean      exact

- The ripening tilt is no longer free:  q = ln(1/f)/(2g) if swirls grow exponentially in the tilt, q ~ f^(-1/2) if they grow in proportion to it (streaks lifted by steady rolls).
- **One number left: f, the share of a burst's swirl that is alive when its neighbours are reloaded.** Slope constant² ∝ g/ln(1/f), or ∝ f^(1/2). In the first case it depends weakly on f, in the second not weakly. The sharing among patches is a law again; the simplest is "equally over all that overlap" (choice).
- g isn't a choice but isn't computed. In uniform shear plane waves have no lasting growth (F2). Steps have it: a step J has bends, and rolls up at about k J/2 for long waves (textbook, inviscid). So **the edges reload the next burst and also feed it**. For a patch flat across the stream this rolls up in the plane; it takes 2-D motion only as far as Wilhelmina's sheets do.
- *Why f can't come from the accounts:* whatever f is, the column obeys them by itself (2.3). For which f it stays alive isn't shown.

**A third form tried:** steps as the objects, merging and splitting, J and centre kept. Splitting is a burst; merging moves momentum *against* the shear and gives energy back to V, so it needs a source. Dropped as a closure; it is form 2 seen from the edges. Forms tried: three.

## 4. Streaks feed rolls, from the equations
An eaten patch of finite width has flanks: V(y,z), a streak. Average along the stream; swirl stress in the cross-plane drives streamwise vorticity ω = ∂w/∂y - ∂v/∂z:

    dω/dt = (∂zz - ∂yy)<vw> + ∂yz(<v²> - <w²>) + viscosity                                                                  exact
    assumed: swirls line up with the *local* gradient n = grad V/|grad V|, Δ = <v_n²> - <v_b²> depends on |grad V| only
    first order in a streak û cos(kz), uniform in y:   v_t = (Δ k²/U') û,   û_t = -U' v     =>     growth² = - Δ k²        (4)

- **Streaks feed rolls, and rolls the streak, when swirls push harder sideways than along the gradient (Δ < 0).** With Δ = 0 nothing happens. The mean shear drops out of the growth.
- Sign of Δ from linear motion, round start, short time x = S t:  <v²> falls as 1 - 4x²/35, <w²> rises as 1 + 8x²/35. So Δ < 0 at first order that differs. (exact at short time, no viscosity; later: not shown)
- For a streak of height scale 1/M, (4) becomes Δ(k² - M²) + U' M² dΔ/dU': the sign can turn for streaks wider than tall.
- *Weak:* "local" needs swirls small against the streak. For like sizes this is a guess. *Known:* Prandtl's secondary flow of the second kind; as an instability [Farrell & Ioannou 2012](https://arxiv.org/abs/1011.1421), [Farrell, Ioannou & Nikolaidis 2017](https://arxiv.org/abs/1607.05018). The short sum (4) I haven't seen; not searched properly.
- It isn't in forms 1 and 2. There K and f stand for it. **So this item is answered beside the forms, not inside them.**

## 5. Laminar flow, and the marks (sections 0, 1, 4)
**Which state lasts.** n = 0 solves everything. Bursts last if one burst in otherwise quiet flow leaves more than one ripe successor; then they multiply until wiping brings it to one. Below, they die. That is a condition on K with viscosity (R0 > 1), not an identity. Both states may be steady at once. (assumed: many bursts, no chance extinction)

| Mark | Form 1 | Form 2 |
|---|---|---|
| 1.1, 1.2 numbers, unknowns | **miss**: K, q | **miss**: f, sharing law; g uncomputed |
| 1.3 uniform carrying | only s enters: holds. Far larger slow swirls: only their shear acts, falls with size | same |
| 1.4 energy | exact, drain named | exact, drain named |
| 1.5 possible averages | V real; normal stresses not given | same |
| 1.6, 1.12 turning, every flow | needs a line along grad V; pipe and jet have one; **no mean flow: no shear, no bursts, no stress; no answer on decay** | same |
| 1.7 rotation about the span | does no work, so (E), (B), W stand. Enters K: for motion uniform along the stream growth² = 2Ω(S - 2Ω), so eating stops at S = 2Ω, a = 1 - 2Ω/S | enters g and a |
| 1.8 wall | no slip yes; **y³ no**: Φ falls as y at a patch end on the wall | same miss |
| 1.9 laminar | n = 0 exact | e = 0 exact |
| 1.10 streaks | not carried | not carried |
| 1.11 nothing added | no split, no answer | same |
| 4 cost | algebra, under a second | 12 000 bursts in about 2 s; one column, minutes at Re_tau 180 (guessed) |

**Multiply swirl on swirl by c.** With w = c u' everything in the patch is the true motion and t = <w_x w_y>/c². h*, η, β don't change, so the slope constant goes to 1/c times itself. Passed, and it proves little: any h* passes.
**Numbers.** Exact: 1/12, 1/24, 1/8, 3/2, bound 2. Solution: η, h*, β, once K is given. Choice: a = 1; strangers (form 1); equal sharing (form 2). **Missing: K with q, or f with g.** R10, R11: the line along grad V fails where grad V = 0; corners parked.

## 6. Already known, ours and in print
- *Searched here:* attached, burst, Kerstein, superposition, reload, offspring, successor, vorticity flux. Hits: **Sibylla's core 3** (`ideas/round_4/sibylla/card.md`: one offspring each; missing: the table R). Form 1 is that idea; new is what makes R fall below its value for a lone burst (wiping) and what R can't get from accounts. I8 (one-dimensional turbulence), I23 (attached eddies, numbers per size from the known stress).
- *Kerstein 1999:* events on a line, energy available, rate C per turnover. **C is my h*.** Our page `odt_constants_across_flows.md` lists C from 3.78 to 12.73 across flows in one report. I chose nothing by it, but it warns that K may differ from flow to flow.
- *Edges make rolls that flatten the shear:* [Montemuro, White, Klewicki & Chini 2020](https://arxiv.org/abs/2006.15801), abstract; close to section 1 with form 2's edges. Step profiles drawn at random: [Ehsani et al. 2024](https://arxiv.org/abs/2401.06315), snippet; Bautista et al. 2019, snippet. Local loss of slope handed to neighbours: sandpiles, [Newman et al. 1996](https://www.osti.gov/biblio/184300), abstract.
- *Perhaps new, not checked:* (E) in before-and-after form, bound (B), "at most double".

## 7. Surprise, kills, weakest point
**Surprise.** In any flow of nearly uniform mean shear, however strong and at any speed, the shear in a patch just before it bursts, averaged over bursts, is never above twice the mean. And randomly placed bursts carry the same stress with viscosity nearly gone as with much of it.
**Kills (B), (E):** a made-up population with η > 2/(2-a) in steady uniform shear. *Limit:* one column, patches as sheets; if patches carry each other (û.grad û), extra terms enter. **Kills form 1:** seeds that fail for other reasons than neighbours or viscosity. **Kills form 2:** f that changes with speed in the log layer. **Kills the idea:** shear reloaded mostly by sideways carrying and not by ends of bursts.
**Is a burst a thing the equations know?** No. (E) holds for any cutting of time into events. Cut finely, a -> 0 and it is Osric's ledger. Only a η D = t/U' is seen by the averages; n and l alone are not.
**Is the question put rightly?** Half. "Who gives shear back" has an exact answer and turns out not to be the bottleneck. "What makes the next burst, and what makes it fail" is.
**Weakest point.** K. The one landing change I tried moved the stress by a factor of 1.56, so it can't be called one harmless number. *Worth going on if* K can be had from one exact problem: one burst in unbounded uniform shear without viscosity, what it leaves and when that ripens. It has no parameter. It is a simulation in uniform shear, which this job may not run, and "ripe" needs a definition without a threshold.
**Not checked.** Form 1 with many sizes; form 2 as a program; walls; patches with width; g; papers beyond abstracts.

## 8. For the lab book (draft; label HINT)
**Question.** Can bursts that reload each other close by themselves?  **Reasoning.** ΔV = Φ', Δs = Φ''; follow ½û² through a burst: Σ∫(s_found - U')Φ = ½Σ∫Φ'² - nu T<û'²>; with W >= a(2-a)S²l³/24 this gives η = <S>/U' <= 2/(2-a).
**Outcome.** Reload needs no viscosity, and is worth at most a factor 2 in stress. Rate and size stay open; a breeding population closes them up to its law K (smallest case: h* = ln m/q).
**Broke on.** The hope that the shear account holds more than momentum: it is its derivative.  **Taught.** Any law for the next burst obeys every account of V, so accounts can't choose the law. Eating shear is a clock; seeds must fail for another reason.
**Unsure.** Whether K exists without a threshold, and whether it is the same in every flow.
