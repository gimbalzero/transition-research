# The wall: what ends a swirl's life at height y (Cuthburg, 2 January 2027)

**JUDGED (Werburgh, 2 January 2027, [report](../../../judge/push_five_life_at_a_wall_derivation.md)): UNSOUND as worded; the formulas hold.** Withdrawn: the bold claim (every wave of finite length loses its stress by shear and pressure; the lasting total sits in ever longer waves; a lone roll ends its own stress by turning), "the life is the brake time" as a result, "no layer" for all births in the plane (only for round ones), "a three-dimensional state exists by persistence". Stands: the old stress summed over k_x as U' times a square (linear, inviscid, endless length), 3 ln2, one root for round births with one brake and a fixed share. Close to known work (Landahl 1980), to be looked up.
Unjudged. Paper, plus checks of our own linear equations. Working: notes.md. Hunches: hunches.md.

## Claim (could be wrong)
**Neither the shear, nor the wall, nor the pressure ever ends a swirl's stress. Beside a wall every birth goes on carrying a positive stress for ever, set by how far its up-and-down motion at long streamwise length has lifted the fluid. Only the other swirls cut it off (viscosity too, at ages about y+ times longer).** So the life at height y is the crowd's brake time, and the layer is an eigenvalue problem for one number, shear times that time.

## 1. One wave family by hand: EXACT for the linearised inviscid equations
Mean U(y), walls v=0, wave (k_x,k_z), k_z not 0. At fixed xi = k_x t, k_x -> 0:
    d_xi q = -i U q + i U'' v,   (d_yy - k_z^2) v = q        (v depends on xi only)
    u -> -(U'/k_x) e^{-iU xi} I,   I(y,xi) = int_0^xi e^{iUz} v(y,z) dz      (lift-up; pressure drops out)
    -Re(u v*) = (U'/k_x) d_xi |I|^2 / 2
Integrate over k_x at one late time t (dk_x = dxi/t, 1/k_x = t/xi), then by parts:

    **stress of a birth at great age, at every height:  -<uv>(y) = U'(y) int_{-inf}^{inf} |I(y,xi)|^2 / (2 xi^2) dxi >= 0**

It has U' 's sign, is zero only if the birth has no v at k_x=0, and dies towards the wall like v^2. The wall changes v (blocking) and so the size, not the fact.
Conditions: smooth birth at k_x=0, no growing or neutral mode there (no inflection suffices), v integrable in xi.
**Check by another route** (wallid.py/.txt): march the full linear equations with pressure at finite k_x, U = ln(1+3y), half channel, four heights. Difference from the formula at t = 40, 80, 160: at most 1.3%, .36%, .09%.
**Round births in even shear, closed form:** -<uv> -> 3 ln2 <v0^2> = 2 ln2 x birth energy. earlier/tear.py: .8065, 1.0625, 1.2199, 1.3036 at St = 4, 8, 16, 32 -> 1.386. (I think Rogers 1991 has this; from memory, unchecked.)

**Viscosity:** the surviving waves keep size ~y, so it takes them at t ~ y^2/nu, y+ times y/u_tau.
**Full Navier-Stokes, exact:** the x-averaged cross flow V=(v,w) obeys d_t om + V.grad om = nu lap om + forcing by x-varying swirls. The mean shear is not in it. Only those swirls and viscosity end a roll.

## 2. Does the height-only layer have one answer?
**Smallest closed model** (ASSUMPTIONS: even shear at height y; one brake rate beta for all energy; births of one fixed shape; the crowd hands back a share 1-m of what the brake takes). r = S/beta, e(x), g(x) = energy and stress of one birth after shear x=St; de/dx = g. Then the whole problem is
    H(r) = 1 + int_0^inf e^{-x/r} g(x) dx = 1/(1-m),     -uv/E = m/r,
    beta = c sqrt(E)/y  =>  y S/u_tau = c r^{3/2} m^{-1/2}.
- Round births: g>0 (computed, x<=200; slope 4/15 at 0, limit 2 ln2), so H rises from 1 to infinity: **exactly one root for every m in (0,1).** Infinity comes from section 1.
- Births already leaning upstream, g(x-a): H first falls, but still **exactly one** (one sign change; Laplace argument, notes 3).
- Births in the x-y plane only: e(x)=1 exactly, H=1: **no layer** (flat.py).
- Births whose lean changes with r: nothing forces one root. **This is where "one, several or none" is decided.**
r(m) = .66, 1.36, 2.24, 3.8, 10.0 at m = .1, .3, .5, .7, .9. The answer is very sensitive to m (d ln r/d ln m = .6 to 8). So the drag needs the crowd's m and c; the wall and shear give only g.

## 3. For a theory like pairs (brakes and kicks come out of the swirls)
Put R = q^2 r, S = sigma q / y. Brake ~ q/y, kicks ~ q^3/y (Theobald), so R = Lyap(brake[r], sigma)^-1 kicks[r] is a nonlinear eigenproblem lambda(sigma) = 1, r normalised. Existence would follow from: lambda(0)<1 (a crowd without shear loses); lambda large at large sigma (section 1, if the kicks put v into k_x=0 and the brake there stays finite); and **flat families repelling**. The last is not given: swirls in the x-y plane form a closed set where section 1 is empty.
**Decides it on paper:** the growth of a tiny three-dimensional disturbance on a flat state (a linear problem). If above 1, a three-dimensional state exists by persistence (to be written out).
**Uniqueness is not forced:** kicks rise with r, brakes lower the answer; no positivity theorem covers both. Deciding: the sign of d lambda/d sigma along the branch.

## What holds for whom
| Statement | Holds for |
|---|---|
| rolls' equation has no mean shear | the fluid, exact |
| old stress = U' x square | the fluid linearised, inviscid; any closure whose answer is this plus a brake |
| brake alone sets the life; H(r)=1/(1-m) | closures with one brake and fixed births |
| lambda(sigma)=1, flat families | pairs and kin; existence and uniqueness not shown |

## Choices, and what forces them
Linearising (the brake and kicks stand for the rest): not forced. One scalar brake, fixed round births, exponential survival, beta ~ sqrt(E)/y: none forced; all are gaps. Even shear over a swirl's height: not forced (U' = u_tau/(kappa y) varies across it); section 1 needs no such thing, section 2 does.

## What would kill it
A linear, inviscid, wall-bounded birth whose old stress differs from the formula. A brake from x-varying swirls that does not act as a brake (returns stress with the other sign). For "one root": births from the crowd whose shape makes H turn twice.

## Not checked
No second person. The claim in the nonlinear fluid (only the linear and the roll statements are exact). Early-age stress beside a wall (may have either sign). g>0 beyond x=200 except by its limit. Pairs: nothing solved. Brake on rolls much larger than y (the 1/ln matter). Published work.
