# Item "splits": four statements from the team on large motions followed exactly (2026-12-26)
Written by the lead from the card, the test and the reply: [card](lucasta/card.md), [test](oriane/test.md), [reply](lucasta/reply.md), [published work](prior_art.md). No form is put forward. Nothing was simulated.

**S1. Who pays between streamwise lengths.** Plane channel, incompressible, no slip, constant force; box periodic along x and z. K = everything uniform along x, mean included; w_kx = waves of length kx; e = int |w_kx|². If K stays bounded and the averages exist,

    bill(kx) = <take from K> - <viscous loss> <= <(s(t) - nu kx²) e>,    s(t) = largest strain rate of K anywhere at that moment;    sum over kx of bill = 0

So every living length with kx² > max s/nu receives net energy from other lengths, and the group of longer ones pays that sum. In the published restricted model, where waves don't act on waves, no such length can live. On the mean shear alone the border is 8.9 wall units.
*Not claimed:* that lengths of hundreds of wall units pay, or that this causes the model's slope error (0.77 against 0.40). That error stays unexplained by us.

**S2. What moving a border can show.** A(b) = mean flow when sizes above b are followed and the rest is replaced by a stand-in; A changes without jumps with b; with everything followed A is the true flow.
- "No change between two borders shows only that the stand-in agrees with itself there: it did what the swirls between the borders did, or made the same error at both."
- "If A doesn't change from 'everything followed' down to 'nothing followed', the averages alone were already right."
- "Marks line 3.3, passed at one border, isn't evidence that the slope is right."

**S3. Building turbulence up from the smallest swirls.** Let trios be admitted in order of size, smallest first, where a trio enters when its largest member (smallest wave number along the walls) does, and let averages follow the change in l from the state at l = infinity, without a source.
- In wall units, with a mean shear of at most u_tau²/nu, all motion with wave numbers along the walls above 0.707 u_tau/nu dies. So the averages start from the laminar state.
- Where laminar flow is linearly stable at every speed (plane Couette flow; pipe flow, by numerical evidence), slices added as weak waves leave it laminar down to l = 0. The equation then follows the laminar solution, not turbulence.
- *Not claimed:* that no other starting state works. A start from weak noise, sent to zero after the plan is made endless, is proposed and not proved.

**S4. "A trio is ended only by swirls smaller than its members".** For T = <u_k u_p u_q>, k + p + q = 0, a further weak wave P with velocity v changes T at second order by

    -(1/2)[(k.v)² + (p.v)² + (q.v)²] T  -  [(k.v)(p.v) T(k-P, p+P, q) + two alike]  +  terms with grad v

(prefactors for one random wave, up to its correlation time). For P much longer than the trio the first two groups cancel. For P of the trio's own size nothing makes the total small.
- "So a rule that lets a trio's memory end by swirls beyond a sharp size ratio, and by no others, isn't derived from the equations at ratio 1 or at any other. The ratio is a closure choice."
- *Not claimed:* that such a rule must be wrong, or that no derived smooth weight exists.

## Search of our own work
Words: border, split, cutoff; stage rule, outside wind, shell elimination, renormalisation; quasilinear, restricted nonlinear, pays other lengths; smaller than all, smallest wave of a trio, frozen at entry. In `turbmom_results/`, `turbmom_derivations.md`, `discriminator/assumptions.md`, `pieces.md`, `ideas/round_3/`.
Hits that bear: `ideas/round_3/outside_wind_card.md` (Runa: thin slices and the stage rule; names the dependence between like sizes as a point without a bound: S4 is close to it); `ideas/round_4/test/severin.md` (c) (conservation can't size the dropped piece); marks 3.3. The hits in derivations on "restricted" and "cutoff" are other uses of the words. No earlier judged ruling on S1 to S4 was found.

**After the ruling:** all four are sound with limits, in narrower words than these. Use only the wordings in the [judge's report](../../judge/splits_derivation.md). The search above missed `judge/round_4_rings_derivation.md`, item 4, which holds most of S4.
