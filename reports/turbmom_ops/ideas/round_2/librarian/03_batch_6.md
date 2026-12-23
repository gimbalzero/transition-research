LIBRARIAN REPORT  commit=d99bcdb143071578c15c5c4539f7f68704c176dd  (branch claude/idea-round-1; Bea; batch 6. Batches 4 and 5 went in my previous report.)

Paths are under /home/user/transition-research/reports/turbmom_ops/ unless they start with `turbmom_results/`. "Not found" refers to the searches listed at the end.

# BATCH 6 (lent from above)

**Your form, l = l0 Phi/Phi0 with a min(y/y', y'/y)^4 kernel over production, was not found.** It differs from everything below in the source (production), the kernel (a power in y'/y) or the use (a ratio on the length).

## 1. Sum or field equation over wall distance, for the near-wall length

| Form tried | What it is | Measured on low-Re channel and pipe |
|---|---|---|
| **Elliptic-blending stress model**, published and P2 fitted (`ideas/v2_p2_frame.md`) | screened elliptic equation for the wall blending; its length comes from k and epsilon | see below |
| **Velocity scale u^2 - L^2 lap(u^2) = abs(tau)/rho**, L = A nu/u_tau (`ideas/inventor_low_re_density_2026-12-23.md`, candidate 3) | screened Poisson over wall distance | paper only, not solved; see below |
| **R35** (`turbmom_results/R35.md`): sigma - d/dy(C l_g^2 d sigma/dy) = abs(tau) | field equation for a stress-like intensity, source abs(tau) | unchanged by construction; see question 2 |
| **v2-f link** nu_t = c v'^2 T (R66 to R68, R80 D1 and D2) | tested with **measured** v'^2; no f equation solved | see below |

**Elliptic blending on channel and pipe (non-row flows).**

| Quantity | fitted | published | simulation |
|---|---|---|---|
| fall of near-wall length, channel 109 / 150 | 0.46 / 0.35 | 0.42 / 0.32 | 0.34 / 0.20 |
| pipe shorter than channel, mean | 2.7% | 3.1% | 4 to 8% |
| friction, channel 109 / 150 / pipe 181 | -2.0 / -4.7 / +0.8% | +0.8 / -2.3 / +2.4% | |

- The fitted set's length at y+ 60 to 100 is 11 to 14% short at Re_tau 1000 and 2 to 6% short at 5200.
- **Plate:** I found no near-wall length reading for this model.

**For comparison, the same fall from other closures** (`b1d/f_omega_result.md`, channel 109 / 150, simulation 0.34 / 0.20). None of these has a wall-distance sum of your kind.

| Closure | fall |
|---|---|
| SST | 0.28 / 0.21 (the only one inside the line) |
| S-A | 0.41 / 0.30 |
| k-epsilon | 0.45 / 0.33 |
| version 1 | 0.22 / 0.15 |
| k-omega | 0.21 / 0.15 |
| SSG/LRR-omega | 0.20 / 0.14 |

**The paper-only screened Poisson form.**
- In a channel its deficit of u^2 at the wall is about 25/Re_tau, nearly uniform below L, zero in Couette flow and small on the plate.
- Two difficulties were noted on paper: a thin cylinder's geometric stress fall is read as lost supply, and the flux-averaged repair gives the pipe twice the channel's effect.

**v2-f link with measured v'^2.**
- In the channel log region, -uv/v'^2 is 0.73 to 0.74 at Re_tau 950 to 4200.
- It does not carry over to free shear.
- It was not read at y+ 10 to 40 for low Re.

**Other relatives.**
- A Kamrin-type screened Poisson "fluidity" and an elliptic relaxation of the uv redistribution (I17): benched. The latter did not reproduce the Couette core.
- Kernels of the mean strain over height (I2, line `nonlocal`, rated N1): benched.
- `ideas/v2_p3_integral.md` (paper): in homogeneous flows any integral over height reduces exactly to a local law.

## 2. A length or viscosity multiplied by "non-local quantity over its constant-stress value"
- **R80 C1 and C2** (`turbmom_results/R80.md`), a priori: factor tau_max^p or tau_mean^p, with max or mean taken from the wall up to y. Each equals 1 at constant stress. Neither met the line on all flows; C1 also did not meet it on its own channel.
- **R35:** uses a **difference**, tau_eff = abs(tau) + sigma - sigma_self, where sigma_self is the same equation with a mirror-image neighbour. Channel, pipe, Couette and single boundary layers are therefore unchanged exactly, so it says nothing about your low-Re fall. Your Phi0 is a different reference (constant stress), so your form does act there.
- **Same round:** `the_book.md` (stress at y+ 70 over its wall value) and `the_deductible.md` (lot speed from the birth stress).

## 3. A clock from the largest stress of the column
- **Exact point:** in a channel or pipe the largest total stress is the wall value. Such a clock equals the wall clock and cannot by itself give a low-Re change.
- **Used:**
  - W/sqrt(tau_max) as a region's turnover time (R52), for free flows.
  - R47 B2, maximum-stress velocity on the length, for free flows.
  - Johnson-King velocity scale and lag, for pressure-gradient layers (literature; reviewed under D70).
- I found no use of it for the near-wall length.

## 4. Wall-normal motion at y+ 10 to 40 from sources farther out
**The fraction is not known here.** I found no simulation result that splits v at those heights by the height of its source.

- **Kim 1989** (abstract and introduction read, via prior-art): slow pressure is larger than rapid except near the wall. Near the wall the pressure-strain contributions are local; away from it they are global. This is about pressure-strain, not v itself.
- **Held channel Re_tau 179** (`data/channel_slow_rapid_gerolymos2013`): pressure-strain split into rapid, slow and wall echo, for diagnosis only. It does not split by source height.
- **Manceau et al. 2001** (secondary sources only): the isotropic kernel assumed by elliptic relaxation is faulty. The correlation is asymmetric across the channel.
- **Exact, linear** (`first_principles/lineB_wall/REPORT.md`; known in part from Hunt & Graham 1978; uniform shear over an impermeable wall): eddies larger than the wall distance add uu and ww but no vv or -uv. Screen-grade tests there say flow-to-flow differences in -uv/vv vanish towards the wall, read higher up than y+ 40.
- **Spectra on file** (`data/channel_spectra_shape`, plane channel Re_tau 550, 950, 2000):
  - The lowest vv planes are at y+ about 100, so none covers y+ 10 to 40.
  - At y+ 100 the median wall-parallel wavenumber times y is 3.6 to 3.9 (wavelength about 1.6 to 1.7 y).
  - That is a size along the wall, not a source location.

# Searches and limits
**Terms:**
- elliptic relaxation or blending, v2-f, screened Poisson, Helmholtz, power kernel, (y/y')
- Phi/Phi0, ratio to the constant-stress value
- largest, maximum or peak stress with time, clock or turnover; one time scale
- wall-normal motion with outer, above or pressure; blocking, inactive, autonomous cycle, Green's function, superposition

**Not searched or not read:**
- Most of `turbmom_derivations.md`.
- The sources behind Kim, Manceau and Gerolymos.
- The web.

**Not opened:** score and run files, sealed or injection material, `b1d/*hst_*` pages, `ideas/wall_layer*`, `direction_two_walls.md`.

**Exposures:** search output from `lines/nonlocal/STATE.md` showed friction errors on benchmark rows. None is repeated here.
