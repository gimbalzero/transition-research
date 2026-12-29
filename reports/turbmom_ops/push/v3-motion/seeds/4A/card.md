# 4A with 3A: "As thick as the eddy can bear" (Hygeburg, 29 Dec 2026). Screen-grade. Hangs on the owner's word.

## 1. Core
The finer motion acts on an eddy of height y as strongly as that eddy can bear and still exist; so U' = u/(kappa y) with kappa the largest value at which the eddy exists in the medium kappa implies. False if the real kappa exceeds it, or eddies live with room to spare. Test: add a little drain in one height band; eddies of that size should go, abruptly.
Picture: finer eddies are syrup. Carried: one eddy and its mean. Given up: the finer motion.

## 2. Forms
**A, local law (the seed).** nu_e uniform over the eddy, nu_e S = u^2(1-f), R = y^2 S/nu_e, so **kappa = 1/sqrt(R*(1-f))** = 1/(y+(1-f)), y+ = y u/nu_e. The eddy problem is the constant-stress wall system (Yang, Willis & Hwang 2019, eq. 4.5). R*, f are outputs of it only once family, meaning of y and box are chosen. Three faults:
- the least R over boxes is generically **not** a fold (least width is), so "branches merge, none is chosen" fails;
- as f nears 1, R nears 0: "least" may pick a greatest-friction state;
- finer copies don't carry 1-f (B).

**B, sum over heights (3A on copies).** -<uv>(y) = sum of g(y/H). With g read off the published state (peak 0.81 at y+ 20, zero by 38), size ratios r >= 1.9 give finer copies **0.000** at the peak, 0.19 needed. A ladder averaging to 1 needs r = 2.58, then runs 0.82 to 1.14: the shear changes sign. A continuum closes momentum but leaves S undetermined, and copies gain no speed (page.md 3). Broken assumption: rungs are copies.

**C, self-similar medium (best).** If the finer motion at y depends only on u and y, nu_e is proportional to u y.
 (U + u).grad(U + u), in the frame moving at c, = -grad p + div(2 nu_e s), div u = 0; mean part included; v = 0 at y = 0; decay above.
**C'':** U' = u/(kappa y), nu_e = kappa u y (1 - g/u^2), g the eddy's own -<uv>: the medium carries what the eddy doesn't.
Unknowns u, p, c, Lx, Lz, kappa. Conditions: momentum, continuity; phase fixes c; one length is the unit (stretch symmetry); Lx/Lz from d(kappa)/d(shape) = 0; kappa at the fold (null vector beyond the shifts), then sup over states. No y+, R, read-off height or f.
**C':** nu_e = lambda u y whatever the eddy does; the eddy's stress lowers the mean shear, so kappa = lambda/(1-F), F the eddies' mean share, unfixed.

**Computed.** In C', for disturbances of any size, shape and time history, gain needs lambda^2 < max int(-uv/y)/int(y 2s:s): **lambda <= 0.6243** (streamwise rolls; spanwise-uniform waves 0.354; grid-converged to 6 figures). No constant enters. It does **not** bound C'' (g thins the medium there).
nu_e vanishing linearly cannot hold no-slip: u, w slip. The join to the molecular wall layer, hence the intercept, is **not given**.

## 3. Choices
| Choice | Standing |
|---|---|
| nu_e proportional to y | forced by dimensions, **given** locality |
| scalar viscosity; gap between eddy and medium | **free** |
| medium's share (C''/C') | **free** |
| family, symmetry | **free** |
| box | forced by the sup, if interior |
| existence, not persistence | **free**, the main claim |
| turbulent, not laminar | **free** premise |
| u where stress varies; y beyond one flat wall | **free** |
| wall join | **open** |
| net, waves | numerical |

**"Least over all"** is never certified by search. A state gives kappa_found <= kappa*; a bound caps it (none yet for C''). Certainty needs the two to meet. A lower time-dependent state raises kappa* and is the one that counts.

## 4. Limits
Laminar: empty medium, a second solution. No shear: nothing. Uniform speed: no change. Far law: logarithm by dimensions; its slope is output, y is put into the medium. Spin: Coriolis in the eddy equations, both walls, no switch. Channel, Couette, pipe: same equations, after choosing u. 2-D, 3-D: need a local y and stress direction, not given.

## 5. Finer motion, 3A, threshold
The eddy hands nu_e 2s:s to the medium; where it goes is not described. page.md 3 needs ever finer motion; the form knows none.
3A with rungs as the drain: coupled through the mean only, a rung of height H has R ~ H+/kappa, far above threshold. Fully coupled down to viscosity it is the whole flow.
Why at threshold: above it the eddy breeds and thickens the syrup, below the reverse. That needs finer motion to respond fast (the gap again) and points to where eddies **persist**, not first exist. Such folds are unstable. Laminar flow also solves; no identity picks.

**Konrad's reasons.** Shear by size only: escaped where stress keeps one sign, returns at a channel centre and twisted means. Steady small patterns in larger gradients: **reaches** (needs a gap or time dependence). Spacing: A, C don't stack; it reappears as the free medium's share. Scalar viscosity: **reaches**.

## 6. Surprise
Under spin the stable side doesn't fade smoothly. Eddies at y feel 2 Omega kappa y/u, so they stop at y* = Ro_c u/(2 Omega kappa): double Omega, halve y*. Ro_c is where C loses its state, **not computed** (Coriolis does no work; the bound can't see it).

## 7. Cost (estimate, untimed)
First decisive: continue a constant-stress state into nu + kappa u y, nu to 0, fold, box: 50-500 core h, above the 30 line. Channel at 180 or 5000: seconds once kappa is known, **if** a wall join existed. A stored kappa is a number from a solve: owner's word.

## 8. Weakest point; nearest work
A mixing-length viscosity whose constant is defined by an eddy's existence. The definition is exact; that nature sits there is not argued. Nearest: Yang et al. (opened, pp. 7-10, 23); Hwang & Cossu's motions under raised eddy viscosity (memory); Sekimoto & Jimenez 2017 (record).

## Kills
A: least R off the fold or running to 0. B: fallen as copies. C: no state at any kappa > 0; sup at endless box; C' and C'' far apart. Core: section 1.

## Forms tried: 7
A least R (weakened); A' least width; B discrete copies (dropped: momentum); B' continuum (dropped: S free, no speed gain); C', C''; D, 3A rungs through the mean only (dropped: not at threshold).

## Comparisons, as they happened (none set anything)
- A on the published least-width state: 0.26 (0.24-0.29 for f +-0.02 by eye); read at y+ 10 to 30: 0.05-0.26. With that state's finite-Re shear: 0.43 (0.37-0.52), not the law's limit. Known 0.41.
- C' ceiling 0.624 (on lambda) against 0.41: above; it could have failed. Says nothing on the sup itself.
- That state's width 50 against minimal turbulence 100 (both as quoted there).
Steering: I knew 0.41; it could have favoured the peak height and C. A was computed before C was built.
