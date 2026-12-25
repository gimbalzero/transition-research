# Route 1, first step: the height spectrum in the viscous limit

Flora, 2026-12-25. Paper, unjudged. **Sections 1 to 3 were pushed before any program was written.** No turbulent flow, no benchmark row, no measured value. I have seen the five pipe values and the two G24 centres
([page](page.md)); nothing here uses them. The perturbation for slow flow is surely known in some form; the prior-art check is running, so nothing is called new.

## 1. Derivation
Slow shear flow, U = y far away (stress/viscosity = 1), over y = h(x,z), mean of h zero, u = 0 on the surface. Expand in h.
- **First order.** On y = 0: u1 = -h along x. For one wave k the decaying Stokes flow in y > 0 with tangential wall velocity a has d_y u = -2|k| a for the part of a along k and -|k| a for the part across k (from (1 - |k|y) e^(-|k|y) and e^(-|k|y)).
  With theta the angle between k and x this gives <h d_y u1_x> = ∫ E(k) |k| (1 + cos² theta) d²k, where ∫ E d²k = <h²>.
- **Second order, mean.** u2_x(0) = -<h d_y u1_x>, and the mean flow without extra stress is y plus a constant.

So the wall seen by a shear along x lies above the mean height by **H_x = ∫ E |k| (1 + cos² theta) d²k**, and by a shear along z by **H_z = ∫ E |k| (1 + sin² theta) d²k**.

## 2. What it says
- With one coefficient c of the smooth wall, the roughness function at small k+ is **c (H_x - H_z)+ = c ∫ E |k| cos(2 theta) d²k**, in wall units. The kernel K of the first page is |k| cos(2 theta) here.
- **For a surface that is the same in all directions this is zero.** Its first effect must come from something this step leaves out: inertia, unsteadiness, or flow through the shifted plane. So for such surfaces, sand, grit and Barros probably among them, the viscous limit gives no onset. That is a limit of this step, stated before the test.
- Ridges across the flow slow it, ridges along it speed it up. This is proof B of the first page, with numbers.

## 3. Test, fixed now
Direct solutions of the full slow-flow problem with no-slip on the true surface: decaying wave solutions, coefficients by least squares on the surface. Steepness s = amplitude x wave number. **Predicted H / (amplitude² x wave number):**
| Case | Surface | Predicted |
|---|---|---|
| 1 | a cos x, shear across the ridges | 1 |
| 2 | a cos x, shear along the ridges | 1/2 |
| 3 | a cos x cos z (3-D) | (1/4)(sqrt 2)(3/2) = 0.5303 |
| 4 | a (cos x + cos 2x) and a (cos x - cos 2x), across | mean of the two: 1 + 2 = 3 |

**Pass, all needed:** (i) within 2% at s = 0.05 in cases 1 to 3 and for the mean in case 4; (ii) the error falls by a factor of 3 to 5 when s goes from 0.1 to 0.05; (iii) in case 4 the two surfaces, which have one spectrum, differ by an amount that falls by about 8 (6 to 10) when s is halved, that is,
third order, relative to amplitude cubed. (iv) Numerical: residual on the surface below 1e-8 of the amplitude, and more waves change H by less than 1e-6 of itself.
**Also reported, no mark:** the error at s = 0.2 and 0.3, to see how steep a surface may be.
**If it fails:** the expansion or my algebra is wrong, and route 1 stops until it is known which.

---
## 4. Outcome (after cfda52d3)
[Script](../../../../validation/turbmom_rough_spectrum_viscous.py), `.log` beside it. **All marks met; mark (iv) only on the second run.** In the first, with 28 waves, case 4 at s = 0.1 left 4.7e-8 of the amplitude on the surface, above the 1e-8 asked.
With 40 waves it is met. The marks were not changed, and H did not move in the digits below.

| Case | Predicted | Direct, s = 0.05 | Error at s = 0.05 / 0.1 / 0.2 / 0.3 |
|---|---|---|---|
| 1 across ridges | 1 | 0.9981 | -0.2 / -0.7 / -2.9 / -6.1% |
| 2 along ridges | 0.5 | 0.4997 | -0.06 / -0.2 / -1.0 / -2.2% |
| 3 egg box | 0.5303 | 0.5298 | -0.1 / -0.4 / -1.5 / -3.2% |
| 4 mean of the pair | 3 | 2.975 | -0.8 / -3.2 / about -11 / about -20% |

The two surfaces of case 4 have one spectrum. Their difference falls by 7.65 when s is halved. At s = 0.05 they already stand +2.4 and -4.1% from the formula. Residuals grow with steepness, so the last two columns of case 4 are rougher.

**What it shows.** The formula is right for slow flow over low surfaces of one wave, and additive for one pair of waves. **What it doesn't show:** anything about turbulence, about c, or about surfaces with a wide spectrum. There the largest waves in the sum are the steepest:
|k| E(k) weighs small scales, and the shape beyond the spectrum already counts for some percent at slopes of 0.05 to 0.1.

**A stronger statement than section 2, by symmetry alone.** In slow flow the depth is a symmetric tensor of the surface. If the surface is statistically the same in all directions, that tensor is a multiple of the unit tensor at **any** height and steepness, so H_x = H_z.
**An isotropic rough wall has no effect linear in k+, whatever its shape.** What starts its effect is not in this step. The archive has this for the linear term ([rough_wall.md](../../ideas/rough_wall.md), section 3); here it only gets its reason.

**Not new.** The prior-art report came after the run: Kamrin, Bazant & Stone (2010) give the same matrix, sum of (2kx² + kz²)/|k| |h_k|², which is |k| (1 + cos² theta) here. That is an independent check of the algebra.

**Next.** The same second-order problem with inertia: a steady flow driven by each wave of the surface in the sheared layer next to a smooth wall. Its viscous-inertial part is exact. What the turbulence does to it needs the exchange from pieces 1 to 3.
