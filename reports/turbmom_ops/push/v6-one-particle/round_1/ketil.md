# Ketil's card: the particle and its surroundings (29 December 2026; from the report, shortened by Tyra; all `HINT`, by hand, unjudged, nothing run)
**On our pages.** A push even in v' fails demand P only if the chances are even in v'. P is a total; it doesn't ask that fluid moving out and fluid moving in each be pushed along its own motion. (*Taken over in past.md.*)

## K1. Sticky meetings
*Claim:* a particle meets one partner at a time, drawn from the same law; pressure removes their approaching velocity along the line of centres and shares momentum equally; the energy removed goes to small sizes.

    d_t f + v.grad f + d_v.[(G - 2 Omega x v - grad Pi) f] = nu lap f + Q
    int phi Q dv = w int int < phi(v - (g.n) n/2) - phi(v) >_n f(v) f(v*) dv dv*,    g = v - v*,  n even on the sphere,  w = sqrt<g²>/L

*By hand:* dR/dt from meetings = w ( -(4/15) R + (k/15) I ); loss = w k/6; departure from evenness fades at (8/5) loss/k, whatever w is. In uniform shear with steady energy: -uv/k = sqrt(10)/8, <vv> = <ww> = k/4, <uu> = 3k/2.
*Other forms:* velocity diffusion with the same average drift; relaxation to a Gaussian; rate going with |g.n|.
*Not forced:* total removal (it is the claim), n even in shear or near a wall, rate the same for all n, partner at the same place, **L and its factor**, the speed in w.
*Not met:* rapid shear; no size put in; powers at the wall. *Weakest:* viscosity on f alone takes no swirl energy.
*Kills the form:* uv ~ y³ failing at the wall. *Kills the claim:* an exact case where return and loss don't share one rate.
*Before (memory):* Curl 1963; Pope's particle models; inelastic Maxwell gases; Rotta. Near version 10.

*Since then (version 10, 29 December, on `claude/v10-gas-of-swirls`):* the hand numbers above are right (a judge there). Not shown either way: that meetings which last a time end up sticky. Version 10 doesn't take K1 up; it stays here.

## K2. The neighbourhood, given my velocity
*Claim:* the push on a particle moving with v is the pressure of the average flow around particles moving with v, and that flow is itself without divergence.
*Exact:* div' <u(x')|v> = 0; <-grad p|v> = -grad' p_c, lap' p_c = -d'_j d'_k <u_j u_k(x')|v>, plus wall terms.
*Form A,* the neighbour knows me only linearly, <u(x')|v> = U' + R(r) R^-1 v'. Then push = mean + M v' + H:(v'v' - R): a line plus a parabola. The mean-shear part M v' gives the exact pull between pressure and velocity for the true R(r).
*Form B,* least lopsided pair: the smallest third averages that meet the exact settled pair budget at every separation.
*Not forced:* linearity; "smallest" and its measure. *Missing:* the law for R. If it comes from the pair equation, this is version 2.
*Kills form A:* it has no slow return to evenness without shear. *Before (memory):* Chou 1945; Adrian's stochastic estimation.

## K3. What I do to my neighbours comes back
Random push from partners under my own law, minus a remembered reaction to my own past. **By Ketil's own word a pair closure of version 2 under another name.** It gives a time per length, no length.

## Where sameness stops
It gives momentum, symmetry between partners and, in K3, a time per unit length. **It gives no length.**
