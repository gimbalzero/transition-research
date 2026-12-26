# Lines, fixed before any number (Wilhelmina, mode LINE, commit 3717aca)
**What I know or expect beforehand.** Osric's log, D78/D83, Farrell & Ioannou's streak model (top exponent zero on a flow that wobbles; streaks, not sheets). I expect inflection growth when an eaten patch stays long; sign of the average at rms 0.5 not known to me. No exponent for sheets seen.

## Statements (by hand)
F1 to F4, C: a statement falls if one counterexample obeys its stated conditions, or one step needs an unstated condition. Failure of F1 or F3 hits the core; F4 only form A; the C claim only form C.
Checks: F1 on a made-up field with my own algebra; F3 by variation; F4 by asking whether exact linear waves in sheets can grow "linearly in s with fixed shape".

## Decisive test for A
**Mean.** Cess formula at Re_tau 190 (textbook constants 0.426, 25.4), h = u_tau = 1; no friction or bulk velocity printed.
**Waves.** (kx,kz) = (1,0) (2,0) (3,0) (4.5,0) (6,0) (9,0) (13,0) (20,0), oblique (1.5,3) (4,4) (4,8) (8,8), and (0,kz) by hand plus one run. For sheets the normal-velocity equation stands alone and the other one only decays, so its exponent is the top exponent; I check this on the full pair in one case.
**Wobble.** s = -b(t) [U' in the middle, given back at two edges], integral of s and of u-hat zero, u-hat = 0 at the walls, mean over time and place subtracted. b: rises in a tenth of the period, falls linearly to zero (reloading by a steady stress), then the next patch at a new height.
Edge width l/6, not more than half the height of the lower edge; half that width as a side check. Heights l = 0.2, 0.4, 0.8 near the wall (lower edge 0.06 to 0.06+l/2, l = 0.8 to 0.2), l = 0.4 detached (lower edge 0.3 to 0.5), l = 0.4 at both walls independently, and one fixed patch (l = 0.8) with random wobble of either sign.
**rms** = square root of < integral s² > / integral U'², over the heights the patches visit. This includes the steep edges. I also print B, the largest eaten share (B = 1: middle quite flat).
**Period** = theta S l²/u_tau², S = mean shear over the patch; theta 0.3, 1, 3 (card) and 0.1 (mine: by the card's own F3 the momentum to bring back is S l²/12 to S l²/8, so 0.1 is nearer to the true reload time).
**Exponent** of energy amplitude: half the average of d ln E/dt; first fifth dropped; error from blocks and members.

### Card's lines, as I will read them
- *Reached zero:* exponent minus 2 errors above zero, same sign on a finer grid, at half the step, and in a second program.
- *A can't live:* exponent plus 2 errors below zero for every wave, patch and theta at rms 1.
- *A escapes:* zero reached at rms 0.5 or less for a roving eaten patch.
- Else undecided. Within 2 errors of zero, or sign changing with grid: no decision for that case.

### Are they fair? Two additions of mine, before computing
1. **B <= 1.** By F3 a swirl gains nothing by emptying more than all. An escape that needs B > 1 is not one an eaten patch can give: then "undecided".
2. **Time.** An escape only at theta = 3 is "undecided": a patch reloaded by the mean stress doesn't last longer than its reload time. Escape at theta <= 1 counts; at 0.1 to 0.3 it is robust.
3. **What each side means.** Made-up wobble is a free energy supply. So "escapes" can only knock out the step "mean must be neutral on average"; it can't show that A lives. And "below zero" closes A for independent wobble of these shapes only: a swirl-made wobble is one special path and might be tuned.
**Would the lines kill something that works?** Known solutions of A1, A2 are waves on a steady profile that is itself neutral (Tollmien-Schlichting waves, finite strength, high Re). There s = 0 and the exponent is zero on the mean itself, so "below zero on a stable mean" doesn't touch them. The streak model isn't a sheet and isn't reached either. Lines kept.

### Validity (else no result)
Plane Poiseuille, Re 10000, k = 1: growth 0.0037397 within 1e-5. Fixed profile: marching equals eigenvalue within 0.01. Mean profile: stable for all waves. Slow limit compared with the average of frozen eigenvalues, as information. Two grids and two steps: same sign, and difference below 2 errors or 10%.
**Correlation.** On escaping cases I read the part of the growth fed by s, p = -integral uv s / E. In a closed A the exact ledger demands <E p> <= 0. If the escape rests on <p> > 0, A must take from its patch when weak and give when strong; I report that, no line.

## Notes added after the checks of the program, before any exponent of a wobbling profile (lines unmoved)
- My rms is dominated by the high shear near the wall: rms 0.25 already means B = 1.0 to 1.45 for roving patches, rms 0.5 B = 2 to 2.9, rms 1 B = 4 to 5.8. So by addition 1 the deciding runs are those with B = 0.5 and 1 (rms below 0.25); I add them. The three rms stay for the card's own lines.
- Seen so far: one patch held for ever at B = 1 is unstable (0.4 to 0.8), the mean is stable (-0.6 to -2.8).

## Added after the first results (information only; no line rests on it)
Crossing share B per patch and theta; two walls with l = 0.6, l = 0.2, and l = 0.4 eaten in step; the vorticity equation alone; the energy account of the marching program; rms in other readings.
