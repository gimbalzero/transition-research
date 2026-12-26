# Swirls that eat their own shear (Osric, 2026-12-26; paper, unjudged; checks.py / checks.log, 14 s, made-up fields and hand examples; no flow solved)
**Answer in five lines**
1. Local loss of shear is real, follows from the momentum equation with no number, and does stop a swirl: at height l and shear S one burst can take at most S² l³/24.
2. On average it isn't a brake of its own. In a steady state swirls lose to their patch exactly what something else (smaller swirls, viscosity) wipes off the patch. The wiping rate is the recovery time.
3. If only the mean stress reloads the patch, no number is missing. But then the strength follows from the stress, and the slope goes back to "mean flow neutral on average", a line already closed.
4. If smaller swirls wipe the patch, the rate is swirl-on-swirl exchange between like sizes: N, the unknown we started from.
5. So as far as I can take it, the road closes as a *separate* road at the recovery time. Of three forms one closes with a poor premise (A), one lacks two numbers (B), one runs into form 1c (C). An examiner should try to break this.

One mechanism, three forms; I had no second core worth a page.
## 1. Exact start
u = U(y) + û + ũ.  U: plane and time mean.  û = P u': patch part, P keeps waves along the wall longer than the patch.  ũ: the rest.  [..] = P(..).  s = dû/dy: local gain of shear, negative when eaten.
Swirl stress on a patch: σ_ij = [u'_i u'_j - û_i û_j].

    mean      0 = G + nu U'' - d<uv>/dy
    patch     dû/dt = L[U] û - P{ û.grad û } - div(σ - <σ>) - grad p̂                  L: shear, rotation, viscosity, no slip
    rest      dũ/dt = L[U] ũ - (û.grad ũ + ũ.grad û) - (ũ.grad ũ, less its part in û) - grad p̃

(What û.grad û leaves outside P belongs to the rest.) **Exact until here.** For patches that are sheets (no change along the wall, v̂ = 0):

    ds/dt = - d²([uv] - <uv>)/dy² + nu s''        so  ∫ s dy over the patch = 0: shear is moved to the patch's upper and lower edge, not lost

**First assumption, in words:** *swirls disturb each other only through the shear they leave in their common patch.* It drops ũ on ũ except for its patch stress. It has no small number behind it when patch and swirl are of like size.
### Four facts, before any closure
**F1. Ledger (exact; made-up 3-D field: miss 5e-20).** What swirls take from patch gradients is what patches lose: -<σ_ij d_j û_i>. Steady state, any flow, summed over height:

    net take of ALL swirls from patches  =  - ∫<ûv̂> U' dy  -  nu ∫<|grad û|²> dy        (rotation does no work)

- Own-eating can cost swirls net energy only up to the patch's viscous loss, small for large patches at high speed. Where patches live on the mean, swirls *gain* from them.
- Split ũ into main swirls and smaller ones:  brake on main swirls = nu<|grad û|²> + take of the smaller ones - patch's own gain =: r <û²>.  **r is the rate at which the patch forgets. Nothing in own-eating supplies it.**
**F2. The local shear is only a clock (exact without viscosity and rotation).** A plane wave in a patch of uniform shear S+s(t) depends on the tilt τ = ∫(S+s)dt alone: tilt 10 gives gain 16.155 for steady, flattened, or briefly reversed shear.
- Eating shear doesn't lower the gain at given tilt; it delays it. It stops growth only by using up the shear.
- Mean shear isn't zero, so τ grows without end and viscosity kills every wave (at nu 1e-3: 11 at tilt 10, 3e-14 at tilt 40). **Eating limits a swirl; it never makes one.** In plain simple shear nothing grows for ever; the limiter needs somebody else's birth. Curved profiles (sharpened edges) or streaks are the only way out.
**F3. Burst ceiling (exact, inviscid sheet of height l with quiet edges).** With Φ(y) = momentum moved in the burst = -∫[uv]dt, s = Φ'':

    energy taken  W = S ∫Φ dy - ½ ∫ Φ'² dy   <=  S² l³/24,   reached when the shear in the patch is gone, Φ = S(l²/4 - y²)/2

W depends on the end state, not on the history (two histories: 0.041667 twice). The mean gives S∫Φ = S² l³/12, twice W: *the other half stays as steps in the patch profile, and somebody has to wipe it.* Same r as in F1. Strength is thus set by size; in endless shear size is free, so strength is too.
**F4. Two averages (hand example, steady wandering).**  d ln E/dt = a(S+s) - d + random part,  ds/dt = -m(E - E0) - r s,  E0 fixed by the mean stress, m = strength of own-eating.
- <s> = 0 by definition of the mean, so <d ln E/dt> = 0 gives **S = d/a, whatever m and r are**; <E> = E0. <sE> = -(r/m)<s²>, F1 again.
- It passes both demands Evander's rule couldn't meet together: own-eating removes exactly the extra average growth that wandering gives (<sE> by hand -0.045; found -0.035 to -0.044, short sample with <s> = 0.005 left over).
- So own-eating settles the *strength*; the *slope* is the ratio of loss to feeding, d/a. At high speed d is smaller swirls, about E^(1/2)/l times a number: N once more.
- *Conditions:* growth linear in s, swirl shape fixed, swirl stays in its patch. With changing shapes the shift is of second order in s, size and sign not known.
## 2. The forms
### Form A. Loaded sheets
A patch is as long and wide as one swirl, wave K. Patches of one K differ in stage. Swirls exact and linear on the patch profile V = U + û:

    dV/dt = G_p + nu V'' - d[uv]/dy        [uv] = stress of w_K, V = 0 at the walls, G_p = G        (A1)
    dw_K/dt = L_K[V(t)] w_K                                                                       (A2)
    U = average of V over patches and stages                                                        (A3)
    present K: average of d ln E_K/dt = 0;  absent K: <= 0 on the V of those present               (A4)

- **Closes?** For given K yes, with no number. The shares of different K don't follow from A1 to A3: a patch without exchange is a channel by itself and any mixture of such patches is a solution. A4 picks waves; that it leaves one answer isn't shown.
- **Patch size:** along the wall by identification (one swirl, one patch: *choice 1*); height comes out of w_K. **Patch shape:** sheet, not streak (*choice 2*). Streak-shaped V(y,z,t) is the restricted nonlinear model: published slope constant 0.71 to 0.77, a miss.
- **Recovery:** the steady stress reloads the shear in about S l²/u_tau². This comes out; nobody puts it in.
- **Weak point:** by F4 the mean must be neutral on average. Its only escape is second order: profiles whose *changes* feed swirls although their mean doesn't. F2: this vanishes for swirls small against the patch.
### Form B. Ledger of bursts (steady, no motion followed)
Each burst of height l at y empties its patch (F3). n(l,y) = bursts per time, plan area patch, height and size:

    -<uv>(y) = ∫∫ n(l,y0) Φ*(y; l, y0) dl dy0,      loss = ∫∫ n S² l³/12,      Φ* solves Φ'' = -U' with Φ = 0 at the patch edges

- **Closes?** No. Two things are missing: how high bursts are (l at given y) and how often they come (n). "Fits under the wall" and "one per own turnover" are numbers from outside. *That sinks B for our purpose.* Also assumed: emptied fully; each finds a fresh patch.
- Published relative with both numbers fitted: one-dimensional turbulence (Kerstein), our I8, dropped.
### Form C. A patch with computed memory (averages)
A patch is a pair of long waves x; swirls are p, q with p + q = x. G_x, G_p = exact linear motion plus drag. All in y,y'.

    0 = Λ_x P_x + P_x Λ_x^H + B_x                                  patch profile: pushed by beats, braked by its own swirls
    Λ_x = L_x[U] + D_x,   D_x û = - div of the stress change of all p,q after û has acted on them, ∫0^inf dt with G_p(t) G_q(t) G_x(t)
    B_x = same integral with R_p R_q                                kick; p and q pay for it
    0 = (L_p[U] + C_p) R_p + h.c. + (gain of p from q by patches x),   C_p = drag from the same trios
    kept: trios whose longest wave is longer than b times the others

- **This supplies Evander's missing memory:** the patch acts back on its swirls (D_x), so its beats don't last for ever. Memory is computed, not chosen.
- **Closes?** Yes, up to one number: the border b (*choice 1*). Two more choices: answers and averages fade alike (2), present values used in the past (3). F1 says the brake sits where b matters most, at like sizes. b = 1 keeps every trio, and C is then a pair closure of the family of form 1c, with its miss in weak shear.
- So own-eating, at the level of pair averages, is **already inside 1c**. What 1c lacks is only the locked phase between a patch and the very swirl that made it (rings p, x, p+x, p-x): road (a).
**Tried and dropped:** one equation for patch strength (E, s) alone (F4: gives d/a, d missing); eaten shear as function of present swirl displacement η, û = ½ d(<η²>U')/dy for streaks: exact but reversible, no loss; mixing at the sharpened edges as birth: number of steps free. Tried in all: six.
## 3. Against the demands
| Demand | A | B | C |
|---|---|---|---|
| energy / momentum | exact / exact | exact given F3 / exact | trio by trio / exact |
| uniform carrying drops out | yes, only V' acts | yes | large-patch effect falls with size only if carrying is in G; to be checked |
| no lasting turbulence at low Re | yes: dropped terms do no net work, energy limit holds | no: n must be told | expected, not shown |
| possible averages | yes, real motion | not known | not sure; same trouble as form 8 |
| no slip, y³ | yes | no wall layer | yes |
| log law as outcome | no length put in; but a neutral mean knows only nu, so I expect none | l = number x y put in | allowed; slope unknown |
| rotation | in L; sheet flow itself feels none | absent | in L |

**Rotation, from the equations only:** without variation along the stream swirl growth² = 2Ω(S - 2Ω) (sign so that the band 0 < 2Ω < S grows). Here simple shear *does* give lasting growth, and eating stops it at S = 2Ω with no swirl-on-swirl loss. So the idea needs exponential growth; plain shear has none. Textbook; no flow data used.
**Mathilde's family.** For a patch in her family,  d(U+û)/dt = G - d{ c[uv] + (1-c)<uv> }/dy + nu(..)'' : momentum flux here would depend on the average over the whole plane. **My premise: a patch keeps its own momentum account; its flux is its own swirls' stress.** That selects c = 1, and uses the same term as slow carrying.
The forms hold c[uv], so they rescale rightly by construction. It picks the member; it doesn't give the number. In A at first order the mean doesn't feel c at all: the mark of a slope set by viscosity.
## 4. The earlier exclusions
- *Linear growth on independent shears (Balthasar B ii):* A and C escape, B has no growth law. In A the shear's history depends on the swirl, and F4 meets both averages.
- *Largest size must be neutral (B i, Hortense):* **A doesn't escape** at first order; it turns "neutral" into "neutral on average". C escapes: beats feed the largest size on a stable mean. B doesn't answer.
- *Steady repeating patterns (A):* not touched; A is not steady, C is averages.
- *"What is dropped" as a class:* A drops like-sized trios, the same step as the restricted model.
## 5. Known before, honestly (seven searches; abstracts and snippets only, plus our prior-art pages)
- Swirl flattens its mean until neutral, strength from that: Malkus, Herring; [Mantic-Lugo et al. 2014](https://infoscience.epfl.ch/record/203698) (cylinder wake); [Michel & Chini](https://arxiv.org/abs/1903.05374), [Chini et al.](https://arxiv.org/abs/2111.08806) (stratified, strength slaved to neutrality). **Form A in space average is theirs.**
- Swirls hold back the streak that feeds them, top growth zero: [Farrell & Ioannou](https://arxiv.org/abs/1607.05020). Self-sustaining process: Waleffe, Hamilton (memory).
- Two variables, turbulence and local shear: [Barkley et al. 2015](https://arxiv.org/abs/1510.09143) (pipe; fitted numbers, memory). Plasma prey and predator: [Diamond et al. 2005](https://ui.adsabs.harvard.edu/abs/2005PPCF...47R..35D/abstract). F4's averages: Volterra; Hofbauer & Sigmund (memory).
- F2: Kelvin waves. F3: "available energy", Kerstein.
- *Perhaps new, not checked:* F1 used as a limit (own-eating is a net brake only at the rate others wipe the patch), and F3's half that must be wiped. Each is a few lines of algebra.
- *Ours in other words* (searched: flatten, own shear, quasilinear, zonal, Landau, amplitude, burst, Kerstein, marginal, predator): I8; I22 (Landau number, killed); inventor 2026-12-22 (rolls, marginal); D78, D83; Evander's reply point 2.
## 6. Prediction, test, cost
**Surprise.** Let swirls eat twice as much of their patch's shear (m = 2; mean equation untouched). Form A: mean shear and mean strength stay, only the wobble of the shear grows (hand example: <s²> 0.088 to 0.178, S and E the same). Most people would say weaker turbulence.
**Second.** Local shear lags local stress by a quarter cycle in patches that nobody wipes; the average product -<[uv]s> measures r directly.
**Cheapest test, hurts A most (minutes, somebody else).** Take a public smooth-channel mean, stable. Add made-up sheet wobbles s(y,t), zero in time average, flattened in the middle and steep at the edges, rms 0.25, 0.5 and 1 times U'. Multiply the linear steps for a set of K and read the average log growth. Fix beforehand: wobble times from 0.3 to 3 times S l²/u_tau².
- *Below zero for every K at rms 1:* form A can't live on a real mean. *Zero reached at rms <= 0.5:* A escapes the neutral-mean line, and I'm wrong in line 3 of the answer.
- *For the core:* in published channel fields, r of patches as large as the main swirls. If r comes mostly from viscosity, F1's "it is N" falls.
- *For C:* b moved by 1.5 either way, counted in the form's own balance.
**Cost at Re_tau 180, counted, not timed (1e9 per s).** A: 576 waves x 2e4 per step x 4e4 steps = 5e11, 0.1 core hour; grows about as Re^1.5 to 2; the line there is about 0.2 to 0.01: between. B: seconds. C: 1c's count without the cap, of order 5 to 80, growth about Re^1: over 2.4.
**Numbers.** A: 0 from outside, 2 choices. B: 2 missing. C: 1 from outside (b), 2 choices.
**Weakest point.** F4 is proved for fixed shapes only. If changing shapes feed swirls strongly, line 3 falls and A deserves a second look. R10, R11: A and B need a plan direction to average over; C doesn't.
