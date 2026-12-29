# Two copies of one particle: the loss to viscosity, exactly (Tyra, 29 December 2026). **known: Drivas & Eyink 2017, Part I, eqs. (5.5) and (5.6), for momentum too** ([search](../../prior_art_reports/v6_two_copies_before.md)); set aside as a foundation
**Set-up.** One single flow u(x,t). Follow a particle from (x,t) *back* in time with a jitter of viscosity's strength:

    d xi = u(xi,s) ds + sqrt(2 nu) dW   (s from t down to 0, xi(t) = x)

and let M be the momentum it collected: M = u_0(xi(0)) + int_0^t ( -grad p + G )(xi(s), s) ds; at a wall the path stops and M counts from there with u = 0.
**Exact, by the Navier-Stokes equation read along the path** (d of u along it is (grad p - G) ds plus sqrt(2 nu) grad u . dW, up to the sign of time):

    u(x,t)  =  E_W[ M ]                                                                        (A)
    Var_W( M )  =  2 nu int_0^t E_W[ |grad u|² (xi(s), s) ] ds                                 (B)

*Corrected after the search.* (1) dW is a backward Itô increment; forward noise gives the wrong sign. (2) **With walls the box average is false for paths that stop there:** it gives a lower bound only. The equality needs paths that bounce off the wall, plus a term for what the wall takes. Below, read "closed box" as "periodic box". (3) That a finite loss makes the *paths* part isn't proved: only the collected momenta must differ, and pressure can do that. The authors themselves write that the momentum form "does not appear to be particularly useful" at high speed and "misses essential physics".

E_W averages over the jitter only, in the *same* flow. Averaging (B) over x in a closed box: **mean variance = 2 × all energy lost to viscosity up to t.** Two copies of the particle, same start, same flow, different jitter, end with different momentum; half the mean square of the difference is the variance.

**In words.** Energy is lost exactly as fast as two copies of one particle lose track of each other's momentum. With no jitter there is no loss.
**Why it may matter here**
- The second unknown of the brief, the loss, gets an exact meaning in the chances of particles, with a direction in time and no number.
- If the loss stays finite as nu goes to 0, two copies must part even then. The parting is made by the flow at larger sizes, not by nu.
- Walls are in it: a path that touches the wall brings zero.

**Tried against it, before asking anyone**
1. *It is an identity.* Laminar flow obeys it too: for steady channel flow both sides grow until all paths have touched the wall. It selects nothing.
2. *It doesn't give the push.* Pressure sits in M, along paths. Taken for a carried dye instead of momentum there is no pressure and the statement is cleaner.
3. *It needs two copies in the same flow, back in time.* That is the chances of a pair along its path, not at one instant: more than f_2 holds. The danger is version 2's memory once more.
4. *Another exact writing?* With impulse in place of momentum (Weber's form) pressure is gone and the copies carry a different thing; its variance isn't the energy loss. So "what the copies lose" depends on what they carry. **Only the reading for momentum gives the energy.**
**What would make it more than an identity:** a law for how two copies part that comes from the flow's own chances, closed by (B) itself: the loss sets the parting (at distance r by eps and r alone), and the parting sets the loss. Whether that circle fixes anything or is empty is the first question.
**Lines for that question, by hand, before any program:** *empty* if, once eps is divided out, the circle holds for any strength of the parting. *Something* if it holds for one value only.

## The circle, by hand (13:10 US Eastern; `HINT`, one hand)
Between the largest and the smallest swirls, steady, with all numbers written out:

| Quantity | Form | Free number |
|---|---|---|
| variance after time s back, from (B) | Var = 2 eps s | none |
| distance of two copies after s, if eps and r alone set it | <r²> = g eps s³ | g |
| velocity difference across r | <|du|²> = C (eps r)^(2/3) | C |
| pressure's share of the collected momentum's difference | c_p eps s | c_p |

*For a carried dye* there is no pressure, and the circle is one relation: ½ <C (eps r)^(2/3)> over the pair's distances at s equals the variance: C × (a function of g and of the shape of the distance's chances) = a known number. **One relation, two numbers.** For any g there is a C that fits.
*For momentum* there is a third number, c_p, and still one relation.
**By the line above: empty as a way to fix the constant.** It ties C to g; it doesn't give either. A second equation, for how copies part, would have to come from the flow's two-time averages along paths, which is what version 2 models.
**What stays of use:** an exact check. Any theory that gives both the velocity differences and the parting of copies, with no number, must meet the relation. That is a test for others, not a foundation for me.
*Not looked at:* the mean flow between walls, where the copies stop at the wall and the place, not the size, sets the scale. That waits for the search.

## Walls (13:25 US Eastern; `HINT`, by hand). The line is closed
Averaged over the flow, (A) with paths that stop at the wall says: U(y) = G × (mean time since the wall) - < pressure pull collected on the way >.
The mean time since the wall obeys the equation of a dye with source 1, and its own unknown flux by the swirls. So one unknown, the stress, becomes two: the flux of that time, and the collected pressure. Nothing ties them. (Ignatius' form 2A in round four, found again: `ideas/round_4/ignatius/card.md`.)
**Closed as a foundation:** no walls: two constants tied, none fixed. Walls: one unknown more. It stays an exact check for others.
