# Two copies of one particle: the loss to viscosity, exactly (Tyra, 29 December 2026). `HINT`, by hand, unjudged; identity believed known, prior art being searched
**Set-up.** One single flow u(x,t). Follow a particle from (x,t) *back* in time with a jitter of viscosity's strength:

    d xi = u(xi,s) ds + sqrt(2 nu) dW   (s from t down to 0, xi(t) = x)

and let M be the momentum it collected: M = u_0(xi(0)) + int_0^t ( -grad p + G )(xi(s), s) ds; at a wall the path stops and M counts from there with u = 0.
**Exact, by the Navier-Stokes equation read along the path** (d of u along it is (grad p - G) ds plus sqrt(2 nu) grad u . dW, up to the sign of time):

    u(x,t)  =  E_W[ M ]                                                                        (A)
    Var_W( M )  =  2 nu int_0^t E_W[ |grad u|² (xi(s), s) ] ds                                 (B)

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
