# Piece 5: supersonic flow with heat. First page (Gideon, 2026-12-25)

Paper, screen-grade, unjudged. No benchmark flow solved, no number from a supersonic flow used.

> **Where it stands (2026-12-25).**
> 1. **Density.** [Judge](../../judge/version2_heat_first_page_derivation.md): the identities of the gas are right, **my step into the forms was UNSOUND**. With rho^(1/2) times the fluctuations, carrying keeps both squares in the full gas equations. But those equations aren't quadratic in these
>    variables, so the 7th and 8th forms don't take them over. My first
>    answer, plain velocity and enthalpy, was ruled [unsound](both_demands.md): its energy isn't bounded. The form that obeys all demands by hand
>    uses the mean density throughout ([page](mean_density_form.md), unjudged): energy, uniform motion, total stress and wall heat are exact. Its price is a wrong divergence, free of cost in uniform shear for averages that don't lean, unknown at walls. **The piece waits for a joined form at constant density.**
> 2. **Memory of heat** ([test](memory_of_heat.md), [finite box](heat_flux_box.md)): the 7th form's words taken literally (only conduction changes a temperature) give half the measured temperature constant, 0.337 against 0.68. One memory for momentum and heat gives 0.76 and the right total flux, but 40% too
>    much flux at middle sizes. **No form passes all marks.**
> 3. **Sound** ([test](sound.md)): lowers a swirl's stress by 1 to 4% at the channel rows' own friction Mach numbers, in a linear estimate. Can't be argued away at the rows' limits.
>
> **For pieces 1 and 2:** any rule for the memory can be tested on temperature in round turbulence, two numbers it wasn't made for. A rule that says only what pressure does to velocity says nothing about heat and fails there.
> **Open:** heat against momentum in shear (the turbulent Prandtl number as an output), walls, the row equations written out.

**The problem in one sentence.** Find the change of the joint two-point average of velocity and temperature fluctuations when density and viscosity vary with height, with the exchange that carries momentum also carrying heat, and no number put
in for how well it does so (no turbulent Prandtl number).

**What the rows ask** (inputs only): channel at bulk Mach 1.5 (three Reynolds numbers) and 3.0 (one), pipe at 1.5 (three). Cold walls at one temperature, ideal gas, uniform pressure, Sutherland viscosity, Pr 0.72 and 0.71, uniform force f per volume.
Output: C_f.

## Unknowns, for the other pieces
**Corrected after the ruling: this counts the gas's own unknowns at uniform pressure, not what a form needs.** The swirl is z = (w, chi), four numbers in place of three, and R = <z z^H>:
- **w = rho^(1/2) u''**, u'' measured from the density-weighted mean velocity U;
- **chi = rho^(1/2) h''**, h'' the enthalpy measured from its density-weighted mean H.

At uniform pressure rho h is constant, so chi alone fixes rho: density is not a further unknown. Means: U, H.

## What is exact
Full equations of a gas, before sound is dropped, unless said.

1. **Carrying conserves both squares.** Continuity gives, for any f and q = rho^(1/2) f:  rho^(1/2) Df/Dt = q_t + u.grad q + (1/2) q div u. The operator u.grad + (1/2) div u is antisymmetric when no fluid passes the walls. So carrying
   makes and destroys neither |w|²/2 (energy) nor chi², **whatever the density does and also with sound**. Demand 3 and the proof that averages stay possible (a real random motion) survive with w and chi. They don't with u'' alone.
2. **At one point R gives what the means need:** <w w> = <rho u'' u''> and <w chi> = <rho u'' h''>, with no density correlation left over. The power 1/2 is the only one for which the square is the energy.
3. **Uniform carrying drops out,** since u'' and h'' are differences.
4. **The swirls' equations:**
   - w_t + u.grad w + (1/2) w div u = - w_y dU/dy + rho^(-1/2) (-grad p + div sigma + f)
   - chi_t + u.grad chi + (1/2) chi div u = - w_y dH/dy + rho^(-1/2) (Dp/Dt + heating by friction + div k grad T)
   
   Momentum and heat differ by pressure, conduction against viscosity, friction heating and the driving force, which acts on momentum only (the last added after the ruling).
5. **Means:** mu dU/dy (averaged) - <w_x w_y> = total stress, linear in y; <w_y chi> - k dT/dy - U (total stress) + (triple and pressure carriage) = energy flux, whose slope is f <u>.
6. **Heat into the wall, without any closure:** q_w = tau_w x (plain, not density-weighted, mean of u over the section). Any solution must return it; a check for whoever solves the rows.
7. **At uniform pressure the heat flux is a volume flux:** <rho v h> = (rho h) <v>, so <w_y chi> = c_p P/(gas constant) x <v>, with <v> = -<rho' v''>/rho_mean.
8. **Which flow is "without divergence".** A particle that moves up at uniform pressure and doesn't conduct keeps its density: div u = 0, not div(rho_mean u) = 0. The second, common in density-weighted models, is wrong here. What is left of div u is conduction and friction
   heating only.
9. **Pressure stays a projection.** With div u = 0 and rho = rho_mean(y), pressure acts on w as rho^(-1/2) grad p, and the solenoidal condition is div(rho^(-1/2) w) = 0: the two are adjoint, so pressure is an orthogonal projection in the plain square of w and does no work.

**Withdrawn after the ruling:** "the seventh and eighth forms take variable density by three replacements". What was wrong:
- the carrying velocity is U + rho^(-1/2) w, and rho^(-1/2) depends on chi, so all powers of chi appear. A form with a product of two needs the mean density in its place, which drops the density fluctuations (about 0.1 at Mach 1.5, 0.3 at Mach 3);
- with the mean density, carrying keeps either the energy or blindness to uniform motion, not both; and a uniform velocity would fade swirls;
- terms linear in chi were lost: viscosity and conductivity changing with temperature, friction heating by the mean shear, the mean force on light and heavy fluid.

**Limits of the items above** (same ruling): 7 and 9 can't both be exact. With div u = 0 and solid walls <v> = 0 and there would be no turbulent heat flux: the small divergence made by conduction and friction may be left out for the fluctuations, never in the mean. 9 holds for any *given* density, but rho = rho_mean(y) is no
state of the gas, since particles keep their density. 8 needs constant heat capacities and steady, uniform pressure. 5: the averages of mu dU/dy and k dT/dy and the triple carriage aren't in R. <w> and <chi> aren't zero. 6 is returned only by a mean energy equation that is conservative and uses the plain <u>.

## Which assumption broke before
Not much was tried ([librarian's search](archive.md)). Version 1 and its relatives put Pr_t = 0.9 in by hand and moved the length to semi-local units: no claim about heat at all. A Mach-dependent damping (Result 42) was fitted to one supersonic case and is off. No version 2 page contains
density or heat. **Nobody here derived a heat flux.**

## What would count
- **Solved:** one rule for the memory of chi, no number put in, that gives the two low-speed constants below, the stress and the heat flux from one R, and the equations above written out for the rows.
- **Proof that it can't be:** the exchange fixed by momentum (pieces 1 and 2) leaves heat undetermined, or gives low-speed heat constants outside the measured range for every memory the pieces rules allow.

## Seen before writing
S-A's old and new error on one supersonic channel row (printed in SPEC section 9, which I was sent to read); no score of our rules. From general knowledge: Pr_t near 0.85 to 0.9 in wall layers; Kaneda's scalar constant 0.34; the DNS constants below.
