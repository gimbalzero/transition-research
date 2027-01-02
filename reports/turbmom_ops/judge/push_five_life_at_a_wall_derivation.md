JUDGE REPORT  mode=DERIVATION  item=push five, what ends a swirl's life at a wall (push/five/cuthburg/)  commit=05d68626
Judge: Werburgh. [O] my own algebra or run, [R] read in committed files, [M] from memory, unchecked.

**VERDICT: UNSOUND as worded; nothing to freeze.** The formula of section 1 is right, and so is 3 ln2. The headline claim drawn from them (claim 5) is wrong as a statement about "a swirl" and isn't shown, and in one exact case is false, for the fluid. Section 2 is a correct exercise with one overreach. Section 3 is a plan, not a result.

| Claim | Ruling |
|---|---|
| 1. Old stress = U' x integral of a square | **UPHELD WITH LIMITS**: smooth packet, summed over k_x, endless length, linear, inviscid |
| 2. 3 ln2 <v0^2> | **UPHELD** |
| 3. Viscous age about y+ times longer | **ONLY AS SCALING**: the factor is .5 to .8 over (ky)^2 |
| 4. Mean shear not in the rolls' equation | **UPHELD** as an equation; "only those swirls and viscosity end a roll" holds for its energy, not its stress |
| 5. "Neither shear, wall nor pressure ever ends a swirl's stress; only the other swirls do"; life = brake time | **NOT UPHELD** |
| 6. H(r) = 1/(1-m), one root | **UPHELD** for round births (g > 0 by computer) and the named leaning family; **"none in the x-y plane" REFUTED** beyond round ones |
| 7. Nonlinear eigenvalue problem | **UPHELD as a programme only**; "a 3-D state exists by persistence" does not follow |

## FINDINGS, most serious first
1. **DECIDES (5). The shear and the pressure do end the stress of every single wave with k_x not 0.** In even shear, k_y = 0 at birth, v0 = 1, size 1/k, no brake [O, w3]:

   | stress at S t = | 2 | 5 | 10 | 20 | 80 | 320 |
   |---|---|---|---|---|---|---|
   | k_x/k = .1 | 1.86 | 3.64 | 3.86 | 2.18 | .220 | .015 |
   | k_x/k = .3 | 1.11 | .87 | .37 | .11 | .008 | .0005 |
   | k_x/k = .6 | .26 | .12 | .038 | .011 | .0007 | .00005 |
   | round births weighted by k_x^2 | .083 | .111 | .056 | .021 | .002 | |

   - The constant total comes from ever fewer, ever longer waves: those with k_x of order 1/t carry it. It is a statement about the part of a birth with k_x near 0, not about the birth's typical swirl.
   - The last row is a smooth birth with no v at k_x = 0. Shear ends its stress as about 1/t^2. So does any packet with a carrier wave along the stream, up to what it holds at k_x = 0. The page gives this exception in section 1, but the bold claim says "**every** birth ... for ever".
   - In ordinary space the stress is constant only as a sum over the plane. The disturbance grows in length like t.
2. **DECIDES (5). In the full inviscid equations a lone roll ends its own stress.** Proof on paper [O]: nothing varies along x. Then u (mean included) is carried unchanged by the cross flow: Du/Dt = 0, since the x-averaged pressure force is zero.
   - So u stays between the smallest and largest U, and <u^2>/2 over the section is fixed. The energy drawn from the mean, the time integral of int(-<uv> dU/dy), is at most half the square of that range. Its long-time mean is therefore zero.
   - If the mean is held by a force along x that depends only on U's own pattern, the plain bound is lost. What remains there is the bounded rise of each particle between the walls.
   - Example: V from psi = sin(ay) sin(bz), a steady exact solution. It lifts for about a quarter turn, then the sign of the lift turns. Turning rates differ from streamline to streamline, so the sum dies out. No other swirl, no viscosity.
   - The linear answer for the same roll is a stress growing as t for ever. So the linear result fails once v0 t is about y. That time, y/v0, is the same size as the page's brake time y/sqrt(E). The page cannot tell "cut by the others" from "cut by its own turning".
   - Limits of this finding: it is proved for swirls uniform along x. For a weak packet of finite length v falls as 1/t and the rise stays of order v0/S, so this argument does not upset it. The page names the nonlinear fluid only under "Not checked"; the headline has no such limit.
3. **DECIDES (5). "So the life at height y is the crowd's brake time" does not follow.** Section 1 is a limit at great age. In the page's own model r = S/beta is .66 to 3.8 for m = .1 to .7. There g(x) is still far below its limit (g(1) = .26, g(4) = .81 of 1.39). The stress is then set by early and middle ages, where tilting and pressure act, and the page says early stress beside a wall "may have either sign". The brake time is put in as an assumption in section 2, not obtained.
4. **DECIDES (6, flat part). "Births in the x-y plane only: e = 1, H = 1: no layer" holds only for round flat births, or round ones tilted by shear.** Flat births with direction density cos^4 about a line 45 degrees upstream give H up to 1.427, and **two** roots [O, w3]:

   | m | .05 | .1 | .2 | .3 | .5 |
   |---|---|---|---|---|---|
   | roots r | .08, 14.9 | .17, 11.5 | .43, 6.3 | none | none |

   flat.py tests round births alone. For them e = 1 is exact: (k0^2/k^2) d(angle at birth) = d(angle now). For others, e(x) is the birth density at the angle that is sheared into the present one. The table row "one brake and fixed births: H(r) = 1/(1-m)" stands; the count of roots depends on the births.
5. **LIMITS (1). The steps, one by one.**
   - *Lift-up and pressure:* right. u0, pressure, k_x-dependence of v0 and a turning part at birth enter at O(1) beside 1/k_x, and vanish in the sum as 1/t or faster.
   - *Parts and sign:* right. Boundary terms need |I|^2/xi -> 0. At xi = 0 the two sides' jumps are both zero, as I ~ xi v0.
   - *v integrable:* stated as a condition, not argued. It is sufficient, not needed: |I| growing slower than sqrt(xi) is enough. In even shear beside a wall v falls as 1/xi^2 with phases U(y) and U(wall) (two integrations by parts) [O]. For curved monotone U this decay is published [M]. Where U' = 0 or U'' changes sign it isn't argued.
   - *Critical layers:* "no inflection suffices" is right for k_z not 0. For concave U the term U''/(U-c) is repulsive both for c inside the range and above it; for c below it, compare with U-c, which has no zero [O]. For convex U the same with signs turned. Nothing of this is on the page. A neutral mode would harm the formula mainly at its own critical height, where I grows as xi.
   - *Order of limits:* k_x -> 0 is taken at fixed k_z. Waves with |k_z| below about 1/t are not covered. For births of finite energy v0 ~ k_z at k_x = 0, which makes the sum over k_z converge; claim 2 shows it in even shear. Beside a wall it isn't argued.
   - *k_z = 0:* rightly excluded. I has no 1/k_z to lean on and u comes from continuity, not from lift-up.
   - *Finite box:* k_x is discrete. Once t is past about L_x/(change of U over the swirl), only the k_x = 0 wave is left; it gives a stress growing as t, and all others die. The plateau is for endless length or earlier times. Not on the page.
   - *"Dies towards the wall like v^2"*: right, as y^2 for births that slip, faster for others.
   - "Never against U'" is about the limit. At finite age a small term of either sign is allowed, and is all there is when the limit is zero.
6. **LIMITS (3). y^2/nu is a scaling; the number in front matters.** Round births, tilting included [O, w2]: half of the peak stress is left at nu k^2 t = .80, .60, .50 for S/(nu k^2) = 100, 1000, 10000. So the age is (.5 to .8) y^2/nu if k = 1/y, and about .015 y^2/nu if the wavelength is y.
   - Peaks are lowered too: .94, 1.23, 1.34 in place of 1.39.
   - Shear-tilted waves at a *fixed* k_x go much sooner, at S t ~ (S k^2/(nu k_x^2))^(1/3) [O, scaling]. The estimate is right because surviving waves have S k_x t of order k, so their k stays bounded. The page does not say this, and it is the whole argument.
   - No slip at the wall was not put into any check. A viscous layer sqrt(nu t) reaches y at the same scale, so the scaling survives.
7. **LIMITS (4). The roll equation is exact** (pressure and mean shear both drop out of x-averaged v, w; x endless or periodic) and well known.
   - The shear is absent only directly. The x-varying swirls that force the roll are fed by the shear, so it cannot be read as "the roll doesn't know the shear". The page says the forcing is there but not this.
   - V.grad om conserves the rolls' energy but moves it among sizes and heights. Finding 2 shows that a roll's *stress* ends by it.
8. **LIMITS (6). The proofs.**
   - *Round births:* complete given g > 0. That is a computation to x = 200 and a limit, not a proof; the page says so. I get g > 0 to x = 1000. H rises because dH/dr = int x e^(-x/r) g dx / r^2.
   - *Leaning:* complete, using g odd and one sign change. It covers round births sheared back by a. The argument works for any births whose g changes sign once from minus to plus with a non-zero sum; it does not cover "births leaning upstream" in general (finding 4 is such a case).
   - *Assumptions:* one brake, fixed births, exponential survival and beta ~ sqrt(E)/y are named as unforced. **Missing from the "Choices" list:** m is a fixed number that does not know r; no energy passes between heights; no wall in g. The first decides the count of roots as much as the births' lean.
   - beta ~ sqrt(E)/y enters only the last line (y S/u_tau), not the root.
9. **LIMITS (7).**
   - lambda(sigma) is defined only if, for each sigma, the normalised problem has one positive solution. Existence also needs continuity, compactness and a convergent sum over partners and ages. The ledger has these open (T1048; log-layer/check.md items 3, 4, 7) [R]. The page's three conditions are therefore not sufficient.
   - "If above 1, a three-dimensional state exists by persistence": repelling flat states give at most that 3-D parts don't die out. A steady state also needs bounded motion and a fixed-point argument. Runaway or oscillation remain possible. "To be written out" is honest, but the sentence says "exists".
   - Section 2 says round flat births have no layer. Then the flat state on which the disturbance is to be grown may not be there at lambda = 1; at which sigma the test is made isn't said.
   - Swirls on k_x = 0 alone are also a closed set (log-layer/derivation.md 1.4) [R]. The page drops it without a word. It probably dies, as nothing feeds its v, w [O, not proved].
   - "Lambda large at large sigma" leans on section 1 with a finite brake at k_x = 0; the brake on rolls larger than y is listed as not checked.
10. **LIMITS (prior work) [M].** Landahl (1980) showed for a localised disturbance in inviscid parallel shear flow, with net lift along x, that the energy grows at least linearly in time; a constant stress is that statement's budget. Ellingsen and Palm (1975) is the k_x = 0 case, Hultgren and Gustavsson (1981) adds viscosity. Moffatt (1967), Townsend, and Rogers (1991) hold the even-shear case; I recall the 2 ln2 law for u^2 there. So claims 1 and 2 are close to known. The page names only Rogers. To be looked up before any word like "new".
11. **LIMITS (checks).**
    - wallid.py tests claim 1 properly: it could have failed on sign, factor or pressure. It uses one profile, one k_z, one birth without turning part. Both sides share the same grid and the same solver in y, so an error there would be common.
    - expected2.md says it was written before the runs. Everything came in one commit, so git cannot confirm it. P2 was marked as not proven; fair.
    - The page's ".09%" is the worst of four heights at t = 160: right.
12. **MINOR.** braked.py's extrapolation "g(200)+(g(200)-g(100)) = 1.3938" overshoots the limit 1.3863; its two grids differ by .25% at x = 200 (1.3801, 1.3766). No effect on the roots.

## What I ran (one core)
- **Replays:** flat and braked identical. wallid: my 300 s limit cut it off before its last line; the lines before are identical, and the last one (t = 160), run alone in 181 s with the same program, gives the same four numbers. So it takes well over a minute.
- **Claim 1, own program** (w1.py: Chebyshev in y, unknowns in the moving phase; other profiles, births, k_z). Sum over k_x, march against formula:

  | case | height | formula | t = 10 | 40 | 160 |
  |---|---|---|---|---|---|
  | concave U, slipping birth with turning part | .105 | 2.2887 | 1.558 | 2.145 | 2.2685 |
  | | .496 | 14.988 | 13.937 | 14.962 | 15.000 |
  | | 1.5 | 30.679 | 24.079 | 30.190 | 30.680 |
  | same U, no-slip birth | .105 | 3.5599 | 2.658 | 3.448 | 3.5522 |
  | | .496 | 81.658 | 70.863 | 80.800 | 81.602 |
  | | 1.5 | 452.09 | 301.76 | 436.23 | 451.04 |
  | parabola, U' changes sign | .104 | 3.0993 | 1.857 | 2.863 | 3.0934 |
  | | .5 | 3.4047 | 3.399 | 3.405 | 3.4048 |
  | | 1.208 | -2.1710 | -2.176 | -2.172 | -2.1711 |
  | | 1.7 | -5.8394 | -5.726 | -5.841 | -5.8393 |

  Worst at t = 160: .9%. The sign follows U' across the top of the parabola.
- **Claim 2, own integral:** 1.38629 by section 1's formula direction by direction; 2 ln2 = 1.38629. By age: .2646, .8065, 1.2199, 1.346, 1.373 at 1, 4, 16, 64, 200 (at 200 my two grids differ by .2%).
- **Claim 6, own roots:** round births .6576, 1.3629, 2.2355, 3.8248, 10.045 for m = .1, .3, .5, .7, .9, as on the page. Leaning by a = 2: 2.57, 3.40, 4.58, 6.84, 15.9; by a = 5: 6.75, 8.26, 10.6, 15.3, 35.6. One root each.

WHAT MAY BE SAID
- "In the linear inviscid equations between walls, without growing or neutral modes, the stress of a smooth birth summed over streamwise wavenumber tends to U' times an integral of a square. It is zero only if the birth has no up-and-down motion at k_x = 0."
- "Each wave with k_x not 0 loses its stress; the lasting total sits in ever longer waves."
- "In even shear, round births tend to 3 ln2 <v0^2>."
- "Viscosity ends it at an age of order 1/(nu k^2)."
- "Mean shear does not enter the x-averaged cross flow directly."
- "With one brake, a fixed share m, no exchange between heights and round births, there is exactly one r for each m (g > 0 computed, not proved)."

WHAT MAY NOT BE SAID
- "Neither the shear, nor the wall, nor the pressure ever ends a swirl's stress"; "every birth goes on for ever"; "only the other swirls cut it off".
- "So the life at height y is the crowd's brake time", as a result.
- "About y+ times longer", as a number.
- "Births in the x-y plane give no layer", without "round".
- "Births leaning upstream give one root", without naming the family.
- "A three-dimensional state exists by persistence"; anything on existence or uniqueness for pairs.
- That claims 1 or 2 are new.

NOT CHECKED: published work (all names from memory); decay of v for curved U at all k_z; viscosity with no slip beside a wall; the sum over k_z beside a wall; finding 2 by a program (paper only, as wall flows beyond linear waves were closed to me); section 3's scalings q/y and q^3/y; hunches.md claims; earlier/gain.py, slip.py and tear.py not run. No comparison with measured values.
Folder: I first wrote my programs into judge_wall/, which held another judge's files. On being told, I moved mine here. I listed that folder's file names and read none of its contents; file birth times show that nothing of the old was overwritten. No file of mine is left there.

Ledger: idea "Only the other swirls end a swirl's stress at a wall, so the life at height y is the crowd's brake time" (Cuthburg, 2 January 2027, 2.1). Tested: paper plus linear inviscid waves between walls, three further profile/birth pairs by the judge; a one-brake model. Outcome: held in part. Shown: old stress summed over k_x = U' x integral of |I|^2/(2 xi^2) (.9% or better at t = 160), 3 ln2 for round births, one root for round births. Contradicted as worded: each wave with k_x not 0 loses its stress by shear and pressure; a lone x-uniform roll ends its own in the full inviscid equations; flat births that are not round give two roots or none. Open: what ends the stress of finite swirls of finite length, own turning against the crowd; g > 0 by proof; root count when m or the births change with r; existence for pairs. Judged: with limits. Proof: this report.
