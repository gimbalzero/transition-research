# Form (b), written out (2026-12-25, by hand, unjudged, no result computed)

One time per triad, with the shared terms. For somebody else to compute. **Said first: Anselm's forms A and B are this form with one more step** (b2 below), already run by its maker: with carrying only it missed and wasn't converged to 2%; with stretching it gave no number. This page removes what may have spoilt that, and doesn't foretell a better end.

## Equations, round turbulence without walls or main flow
Waves k + p + q = 0, members 1, 2, 3. R(k) = r(k) P(k), r = E/(4 pi k²), P_ij = δ_ij - k_i k_j/k².
1. **Correlation:** T = θ(k,p,q) σ(k,p,q), θ the same for all three members, σ the exact Gaussian source.
2. **One stirring wave m** with direction e across m acts on a member arriving at k from k - m:
 L_ab(k; m, e) = P_ac(k) [ (e.k) δ_cb + e_c m_b ]. The first part carries, the second stretches; P adds the pressure.
3. **Loss by all stirrers.** Member j is hit first, by -m, and i last, by m:
 (D σ)(k,p,q) = sum over i of ∫d³m r(m) w_i(m) sum over e of L_i(m,e) [ sum over j of L_j(-m,e) σ ],
 where σ is read at the triad in which i and j are shifted by -m and +m, and at the triad itself for i = j. (The factor (-i)² = -1 is taken out, so D is a loss when positive.)
4. **Rate and time:** μ = <σ, Dσ> / <σ, σ>, sums over all components, **1/θ = μ + ν(k² + p² + q²)**.
5. **Exchange:** the exact coefficients on T. E follows from the energy balance.

**b1 and b2.** In b1, as I first worded it, neighbours count as built like the source: D acts on σ, and μ is an explicit integral. In b2, Anselm's version, D acts on θσ with θ of the neighbour, and θ solves an integral equation. b1 needs no such solve. They differ by how much θ varies between neighbours. Both have to be reported.

## The equal triad
σ and T are zero there by symmetry, for any round T (ruling). So μ is 0/0. **The limit is one number, whatever the direction:** let x = (x1, x2) be the two small changes of shape. σ = x_α σ_α + ..., and Dσ is zero there too, so Dσ = x_α D_α + ... Then
 μ = x_α x_β <σ_α, D_β> / (x_α x_β <σ_α, σ_β>).
Exchanging the three members turns and mirrors the x plane like an equal triangle and leaves both products unchanged. The symmetric part of a 2 x 2 matrix with that symmetry is a multiple of 1. Hence
 **μ(equal) = sum_α <σ_α, D_α> / sum_α <σ_α, σ_α>,** in coordinates x in which those exchanges are true turns and mirrors, for instance the logarithms of the three sides with their mean taken off.
*In a program:* take the ratio of these derivative sums at the equal triad, not of the values; near it, either enough digits or a smooth join. Never read a table by straight lines there. A change of size alone keeps σ at zero and must be left out of x.
*Check:* for a uniform gradient the limits are about 2.6 (straining) and 2.67 (turning), the judge's values.

## How long a stirrer lasts: a constraint that is weaker than we thought
Anselm and the ruling both ask for one w_m in all nine terms. **By hand less is needed.** Between the two hits there are four waves. If i is hit last, they are the triad with i shifted by -m, and m, **whatever j was**. So the nine terms split into three groups of three, each with its own set of four; within a group carrying cancels by itself, since the inner sum
over j is e.(k + p + q) = 0 for m to zero. Checked on made-up triads: each group falls as m² (`validation/turbmom_v2_memory_route1.py`, line 5, added today).
**So w may depend on m, on the triad and on which member is hit last, as long as it depends on the set of four waves only.** That makes room for cut 5 below.

## The cuts of the ladder, and what each means for (b)
θ_eq(m) = the time of the equal triad of size m, by the limit above. If w is c times a time that goes with θ, then in an endless range Ko goes as **c^(1/3)** for one fixed way of building it.

| Cut | w | Its physical sentence | What it costs or breaks |
|---|---|---|---|
| 1. The stirrer never tires | grows with the lag, so the curve is exp(-D' s²/2) and θ = sqrt(pi/(2D')), D' = μ with w = 1 | only the first bend is known, and it decides (my Route 2) | no ladder at all, no self-reference. Kicks as short as the triad's own life count as lasting. Not c^(1/3): another curve |
| 2. A stirrer lasts as a triad of its size | θ_eq(m), c = 1 | what stirs is itself held by three | under viscosity alone a lone wave gets a third of its true life |
| 3. Wear shared by members | c = 3 | a stirrer is one swirl | right for a lone wave under viscosity; forgets that the three must hold too |
| 4. Four hold together, equal shares | c = 3/4 | the four last 3/4 as long as three | right for four equal waves under viscosity; still a function of m only, so wrong for a small m on a large triad or the reverse |
| 5. Four hold together, by the set | w_i(m) = [ sum of the four members' shares ]^-1, or the same D for sets of four | the time belongs to the four waves in between | needs a rule for a member's share, or the time of five. Largest swirls no longer last long as stirrers: the triad's own life bounds them |
| 6. Never cut | w from sets of four, five, ... with one and the same D | nothing is special at any rung | an infinite system. Whether it converges isn't known |

- Cuts 2 to 4 are Anselm's W1 to W3 in spirit. Cuts 3 and 4 differ by the cube root of 4, a factor 1.59 in Ko. **No choice may be made by its result;** whoever computes reports all.
- For m far larger than the triad, cuts 2 to 4 give long lives, as m^(-2/3). Finite wear then rests on the cancelling alone. Cut 5 doesn't lean on it.
- *I give no preference.* The argument belongs to whoever finds a reason.

## Which demands (b) meets, by hand
| Demand | State |
|---|---|
| Energy, triad by triad | yes, one θ for all three |
| Viscosity alone | yes, item 4 |
| Carrying | yes to second order, with w by the set of four or common to all nine terms |
| Loss never negative | **not guaranteed** with stretching. With carrying only: yes for D as a whole; for μ by b1 as well, since it is D's mean value on the source, if w is common to all terms. With w by the group: open |
| Averages stay possible, round states | where θ >= 0, by the known argument for one-time closures. Other states: no |
| Still fluid | **open to no.** Without walls (b) has nothing to break. Across a layer, one number per triad of waves isn't defined, so (b) can't be carried over as it stands |
| Main flow, turning | not in it. T must then move exactly, which one number can't do |
**So (b) is a test of the idea in box turbulence, not a candidate for the joined equation.** Even a hit in Ko would only say that shared wear has the right size there.

## For whoever computes it
Report b1 and b2, carrying only and full, all cuts: Ko, then skewness and weak shear in the bench (it takes θ per triad). Two grids within 2%. Lower the smallest m tenfold: below 2% change. Known answers first: the shape limits above; ρ of the ruling, 1.063 and 2.390, for uniform gradients; Anselm's form A for b2 with carrying only.
A negative μ anywhere is reported with its shapes, not cut off.
