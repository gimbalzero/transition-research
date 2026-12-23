GROWER REPORT  idea=middleman, second version (Milo)  commit=b07026f

HEAD was b07026f when I started and fbfc7f1 when I finished; the changes are other people's. I edited, committed and pushed nothing. All numbers are screen-grade. This card stands beside the first one. Notation as there: R = -2 Omega/S, St = S x eddy life, k0 = birth energy, path = sqrt(k0) x life, K = roll wavenumber, p = (K path)^2, L = 1/(4<1/s>).

# WHAT CHANGED
1. **The middleman has a definition that can be cut out of a field**: motion the shear can't turn over within its own life, |kx/kz| < b/S = 0.34.
2. **x is gone.** The roll must fit the room and be no smaller than an eddy's path. Those two limits leave x between 1 and 1.23. The hungriest roll lies inside.
3. **The diverging sum is gone.** One history rule works for every R.
4. **Correction to card 1.** Rolls and near-roll eddies can't be separated by a cut. A cut removes both, so the prediction is restated, and it is stronger.
5. **Poor a-priori stress:** the outer half comes from the length, the buffer layer from the wall factor on v.

# THE FORM I PUT FORWARD: F2d
F2c of card 1, with three changes:
- **Roll size.** p = the value in [(path/L)^2, 1] that maximises the roll's take from the mean flow, c Lambda^2/p. c and Lambda come from the 2x2 roll matrix with the viscous loss nu K^2 included. If no roll grows, p = 1. In free flow L is l/a, with l the carried length.
- **Friction limit.** The eddies' friction on the roll (D_uu, D_ss) is never allowed to be negative.
- **Age rule** of question 5.

F1 with the same rules (F1e) is its local limit.

| Number | Value | Status |
|---|---|---|
| phi | 0.436 ± 3.5% | fitted |
| a | 0.813 ± 1.3% | fitted |
| C_e1 (free flows only) | 1.533 ± 0.02 | fitted, from plain-shear P/eps 1.563 |
| beta (roll break-up) | 1 | **chosen** |
| lower size limit, K L >= 1 | 1 | **chosen** (roll fits the room) |
| upper size limit, K path <= 1 | 1 | **chosen** (roll no smaller than an eddy) |
| 1/3 in the length equation | 1/3 | theory (Saffman decay) |

**Count: 3 fitted, 3 chosen, 1 from theory.** Wall flows use 2 fitted and 3 chosen. The second fit, with beta free, was not finished, so beta = 1 has no new support.

**Calibration.** Same three pipe profiles, log-layer stresses and plain shear as before. Chi^2 = 15.0 for 46 residuals (F2c: 17.7).
- Log layer: kappa 0.430, uu 3.42, vv 1.40, ww 2.03 (over the stress), roll share of the stress 35%.
- Plain shear: b11 0.219, b22 -0.169, b12 -0.145, S k/eps 5.4, roll share 33%.
- Pipe, 12 conditions, R+ 3.3e3 to 5.3e5: U_b+ errors +1.4, +1.1, +0.7, +0.6, +0.6, +0.3, +0.4, +0.5, +0.2, +0.6, +0.7, +0.6%. Centreline -0.4 to -1.3%. Worst profile point -0.7 wall units.

# THE SEVEN QUESTIONS

## 1. What the middleman is, and how to cut a field
A wave with streamwise wavenumber kx is tilted by the shear at rate S kx/kz. It stays a roll only if it breaks up before it is tilted over. With break-up rate b that means |kx/kz| < b/S. The forms give b/S = 0.33 to 0.36.

**The cut.** Fourier transform along x and z at each height. "Long part" = all modes with |kx/kz| < c. It is a ratio, so it needs no height, no life and no box length. The line kx = 0 is a slice whose width is set by the box.

**But the cut doesn't isolate the roll.** Isotropically born eddies also put about half of their -uv inside c = 0.3. Card 1's 35% is the roll's share of the whole. Of that, 15 points of the total lie inside c = 0.3 and 22 inside c = 0.5; the rest is tilted roll.

**Predicted share of the total inside c**, the same at every height from y+ 100 to 600. I fixed this table before opening the channel distributions, though I already knew your kx = 0 shares. The "measured" columns are my sums over `shape_distributions.npz`, 11 planes, Re_tau 550 to 2000.

| c | -uv form | -uv measured | uu form | uu measured | vv form | vv measured | ww form | ww measured |
|---|---|---|---|---|---|---|---|---|
| 0.05 | .09 | .10-.17 | .08 | .11-.18 | .04 | .05-.06 | .01 | .02-.03 |
| 0.1 | .17 | .23-.31 | .16 | .24-.33 | .08 | .10-.12 | .02 | .03-.07 |
| 0.2 | .33 | .42-.49 | .31 | .43-.52 | .16 | .20-.23 | .05 | .08-.14 |
| 0.3 | .47 | .54-.61 | .43 | .55-.62 | .24 | .27-.32 | .09 | .13-.20 |
| 0.5 | .68 | .69-.75 | .62 | .68-.74 | .37 | .39-.45 | .18 | .22-.31 |
| 1.0 | .97 | .89-.92 | .86 | .85-.87 | .60 | .59-.65 | .41 | .44-.52 |

- **What agrees:** the measured shares hardly depend on height or Reynolds number at a fixed ratio, as predicted. Levels agree within 0.05 to 0.1 for c >= 0.3.
- **What doesn't:** nature has about 1.5 times more stress at c = 0.05 to 0.1. Real rolls are longer-lived than my b/S.
- **What it doesn't show:** eddies alone give nearly the same -uv curve (.18 at c = 0.1, .49 at 0.3). The agreement supports the eddy half of the form and says little about the roll.
- **The line kx = 0:** the form gives -uv 0.7, 1.5, 2.8 and 4.4% at y/h 0.05, 0.1, 0.19 and 0.3. Measured: 2.4, 2.9 to 4.3, 3.9 to 6.9 and 4.5 to 8.1%. So 35% and 2 to 8% are not in conflict, but I am low by a factor of 1.0 to 3.4. This takes a box 8 pi h long and kz y = 1.5; the box length is from memory.

## 2. The surprising prediction, for this cut
**Filtering a finished field and removing the same modes at every time step should give very different answers.** Plain shear, modes |kx/kz| < c removed, compared at the full flow's S tau = 2.0:

| c | -uv/k, modes dropped from the statistics only | -uv/k, modes removed every step | growth rate/S (full: +0.105) |
|---|---|---|---|
| 0.05 | .281 | .217 | -.01 |
| 0.1 | .272 | .206 | -.03 |
| 0.2 | .251 | .183 | -.07 |
| 0.3 | .228 | .160 | -.11 |

Spread over constant sets: ±0.003 in -uv/k, ±0.03 in growth rate.

**The number to test: at c = 0.2, -uv/k = 0.17 ± 0.02 with removal at every step, against 0.25 ± 0.01 by filtering alone. Energy at St 12 is 1.5 ± 0.4 times its start, against 4.0 without removal.** If S tau is free to rise, the form gives slow growth up to c = 0.3 and none from 0.4. If rolls don't feed anything, the two columns are equal.

**In a wall layer** (length held, second code): kappa = 0.27, 0.24, 0.21, 0.155, 0.105 for c = 0, 0.05, 0.1, 0.2, 0.3. No steady turbulent layer exists for c >= 0.5.

**Jimenez and Pinelli 1999.** I could read only the abstract; the full text is restricted. It says that interrupting either streak formation or vortex formation makes the flow laminar at moderate Reynolds number. A related 1997 meeting abstract, seen through a search summary, says damping the streaks is enough. **Card 1's reading contradicts this:** F2d with only the roll removed stays turbulent, with friction at fixed Re_tau of 0.58 at Re_tau 200 and 0.50 at 1500. With the near-roll eddies removed as well, the form does predict that turbulence ends at a wide enough cut. I give up "remove only the rolls" as an experiment, because no filter can do it.

**Cheap simulation:** sheared periodic box, 192 x 96 x 96, about 4:2:1 or longer in x, so that several kx lie inside the wedge. Taylor Reynolds number 40 to 60. Start from a developed sheared field and run 12 to 15 shear times. Runs: full flow, c = 0.1, c = 0.2, plus one repeat at 256 x 128 x 128. One transform pair takes 0.09 s on this core, so I estimate about 1 hour per small run and 2 to 4 for the large one. **I did not run it,** so the prediction stays blind.

## 3. Good friction, poor a-priori stress
Channel at Re_tau 2004, measured gradient put in, one ingredient at a time replaced by its measured value:

| -uv at y+ | 15 | 30 | 100 | 401 | 1002 | 1603 |
|---|---|---|---|---|---|---|
| measured | .658 | .879 | .926 | .794 | .496 | .200 |
| form | 1.252 | 1.107 | .824 | .924 | .768 | .399 |
| length from nu_t^(3/4)/eps^(1/4) | .061 | .443 | .788 | .810 | .519 | .204 |
| length from k^(3/2)/eps | 3.85 | 2.89 | 1.27 | .772 | .389 | .119 |
| life = phi k/eps | far too large everywhere (13 to 25) | | | | | |
| energy k | 1.339 | 1.305 | 1.027 | .979 | .701 | .339 |
| roll set to 0.35 of measured -uv | .990 | 1.013 | .825 | .905 | .733 | .378 |

- **Outer half: the length.** Setting it cures the stress. L is about 25% too long at mid-height, like the archive's 30 to 36%. The first measured length contains the measured stress, so that cure is partly circular. The second doesn't, and it overcorrects. Together they say "shorter", by an amount between the two. The life and the roll don't cure it.
- **Buffer layer: none of the three.** The culprit is the wall factor on v. vv at y+ 15 is 0.82 in the form and 0.32 measured, while k is right within 2%. Squaring the factor overshoots (stress 0.20). The roll makes it worse, being fed too well by that vv.
- **Why friction is still good.** When the flow is solved, the force balance fixes the stress and errors go into S. S goes as 1/length and the outer layer carries little of the velocity. In the pipe, L is right to about 10%. The buffer error costs up to 0.7 in U+.
- **PARKED:** the channel length (waits for a law inside someone's core), and a wall factor that gives vv 0.3 at y+ 15 without a new constant.

## 4. What fixes x
Two conditions from the core, and they nearly meet:
- **The roll fits the room:** K L >= 1, so p >= a^2 = 0.66.
- **It is no smaller than the path of the eddies that feed it:** K path <= 1, so p <= 1.

So 1 <= x <= 1/a = 1.23. At St 1.3 in plain shear the hungriest roll has p = 0.90, x = 1.17, and nothing about x was fitted.

"Hungriest" alone isn't enough. For -1 < R < 0 it chooses an infinitely large roll (tried and dropped as F1f). The room is needed. That is the lesson F3 carries back: the walls set the largest roll. F3 was not rerun this round.

## 5. The divergence, as one rule
**Growing or changing flow (used for the blind runs).** Keep the birth history:

E(t) = A(t) k_e(0) exp(-s(t)) + integral of B(t') A(t-t') exp(-(s(t)-s(t'))) dt', with s = integral of dt/tau.

- A(age) is the packet solution at that R. Births B = (1-phi) sqrt(k0) k_e/l + C S - dm/dt.
- The same weights applied to the response histories give D.
- At finite time nothing diverges, at any R.

**Steady or self-similar state.** Let g = 2 sqrt(max(0, -R(1+R))). Unknowns are the effective life St' and a condensate n >= 0, with n (1/g - St') = 0. If the balance can't be met with St' < 1/g, hold St' there and put the excess n into streamwise-constant motion, split uu : ss = (1+R) : -R, with stress g n. For g = 0 the condensate never appears. My program stops at 0.97/g. This gives growth at every R from -1.0 to +0.10.

**Blind table.** Start S k/eps = 18, isotropic, Taylor Reynolds number 32. Energy over its start; brackets give the spread over constants, C_e1 ± 0.05 and roll seed 0.3 to 3% of the energy.

| R | St 2 | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|
| 0 | 1.38 | 2.28 | 3.4 | 4.8 (4.5-5.4) | 6.2 | 8.1 | 10.4 (8.8-13.1) |
| -1/2 | 1.46 | 3.6 | 11.5 | 38 (31-49) | 88 | 154 | 220 (120-520) |
| -1 | 1.30 | 1.86 | 2.5 | 3.2 (2.9-3.7) | 3.8 | 4.6 | 5.6 (4.7-7.4) |
| -3/2 | 1.04 | .76 | .64 | .53 (.52-.55) | .45 | .38 | .33 (.32-.34) |
| +1/2 | 1.15 | 1.01 | .89 | .78 (.75-.80) | .69 | .61 | .54 (.51-.56) |

| R | b11, b22, b33, b12 at St 8 | at St 14 |
|---|---|---|
| 0 | .353, -.270, -.083, -.100 | .344, -.256, -.088, -.101 |
| -1/2 | .077, .025, -.102, -.327 | .048, .018, -.066, -.250 |
| -1 | -.264, .174, .090, -.078 | -.259, .179, .079, -.074 |
| -3/2 | -.136, -.088, .224, +.025 | -.145, -.131, .276, +.023 |
| +1/2 | .168, -.240, .072, +.011 | .171, -.264, .093, +.014 |

- **My honest error** is wider than the brackets: ±20% in energy at St 8 and ±35% at St 14. For R = -1/2 a factor of 2. b_ij ±0.05 at St 8 and ±0.10 at St 14.
- **Not fully blind.** The packet gives 4.4 at R = -1, St 14, and 0.60 at R = +1/2, St 8. I don't know whether the start is the same. I changed nothing because of them.
- **Upper end:** late growth is zero near R = +0.15 to +0.2.
- **Check on open data, not fitted.** The very-fast-shear run in the data pack (S k/eps 16.8, R = 0): measured 2.25, 4.78, 8.68, 11.55 at St 4, 8, 12, 14; form (constants of card 1) 2.23, 4.59, 7.7, 9.9.
- The same run shows where the form errs: b11 is .34 at St 8 and .31 at St 14 against about .43 and .50 measured. The form's eddies forget their stretching too soon.
- The three other open runs, started from an undeveloped spectrum, first lose far more energy than the form allows (0.23 to 0.57 against 0.74 at St 2). If the blind case starts that way, my energies are too high.

## 6. Zero wall stress
Nothing in the form contains the wall friction velocity. Eddy life, wall factor and roll size use sqrt(k0), L and nu, so all stay finite.
- With stress growing as alpha y, the thickness of the viscous zone goes as (nu^2/alpha)^(1/3).
- Above it: **U = 3.2 sqrt(alpha y) + constant** (3.2 to 3.7 over four constant sets). Energy diffusing down from above lowers this from the purely local 2/kappa = 4.65.
- There k is 4.4 times the local stress, against 3.4 in the log layer, and the roll share is 38%.

This is an algebraic similarity result, not a flow solve, and it was compared with no data. The two codes share the balance I wrote down, so they check arithmetic, not that balance.

## 7. The one form
F2d, as set out above: 3 fitted, 3 chosen, 1 from theory.

# EXACT LIMITS
Unchanged from card 1 for F2c, except these:
- **Wall:** the wall factors are those of F2c, where I measured -uv ~ y^3.6 to y^4.1. I did not re-measure the exponent for F2d.
- **Low Reynolds number:** turbulence fades between Re_tau 45 and 30, too low.
- **Zero stress, no shear, moving or turning observer:** as before. The new rules use only path, L, S and Omega.

# WHAT WOULD KILL
- **F2d:** channel or pipe rolls clearly larger than the room or smaller than an eddy's path; the energy table wrong beyond my stated error.
- **The wedge definition:** measured shares at fixed c that drift with height (the open channel data show little drift).
- **The core:** removal every step giving the same -uv/k as filtering at c = 0.2; or measured W (the archive's exact budget) zero or negative summed over the wedge modes in plain shear.

# KNOWN WEAKNESSES
1. K path is about 0.95, so the scale separation behind the return is absent. It is an order-of-magnitude closure that calibrates well.
2. Three order-one limits are chosen. If beta moves from 1 to 1.35, kappa goes from 0.43 to 0.375.
3. Buffer-layer vv is 2.5 times too large; channel length 25% too long at mid-height.
4. Anisotropy at fast shear decays too soon; decay from undeveloped starts is too slow.
5. The window's upper end, about +0.15 to +0.2, is low if turbulence is ever shown to live at higher R.
6. The share test in question 1 barely distinguishes "with rolls" from "without".

# FORMS THIS ROUND: 6 (total with card 1: 19)
| Form | Fate |
|---|---|
| F1e, F1 with size limits, hungriest roll, condensate rule | kept, local limit of F2d |
| F1f, hungriest roll with no lower limit | dropped: infinite roll for -1 < R < 0 |
| F1g, sum over all roll sizes per e-fold | not pursued: 0.25 to 0.37 against 0.17 for one roll at St 1.3, would need a new beta |
| F2d | **put forward** |
| F2T, history form for changing flows | kept, the free-flow version of F2d |
| F2d with squared or thicker wall factor | diagnosis only, dropped |

**Two codes.**
- Eddy table, ceiling 0.228 and wedge shares: time stepping, and a separate closed-form solution.
- Blind energies at R = 0, -1/2 and -1: history integral, and 24000 individual packets with random death. They agree within 5% at R = 0 and -1 and 9% at R = -1/2 (packets lower).
- **Computed once only:** R = -3/2 and +1/2 of the blind table, the pipe and channel solves (F2c and F2d share a design), and the removal growth rates.

**Solves.** About 106 completed wall-flow solves counted: 66 for the fit, 12 pipe, 18 channel with and without rolls, the rest checks. A second fit was cut off and may add up to about 100. Smooth channel and pipe only, all through the guard; none was stopped. A-priori channel evaluations: 21.

# QUESTIONS FOR THE LIBRARIAN
1. Is there a measured W from the exact budget, summed over a band of kx/kz rather than at kx = 0 only?
2. Has anyone here tested a kinematic wall factor on v that gives vv near 0.3 at y+ 15?
3. Was a selection rule of the kind "largest that fits, smallest that can be fed" tried for any other structure size?
4. Is there a file with the channel's kx-kz spectra below y+ 100?
5. Does the archive hold any deficit-law slope for a wall with zero stress that was *derived*, not fitted? I don't want the measured one.
6. Do we have the full text of Jimenez and Pinelli 1999?

# FILES READ
This round:
- `data/channel_spectra_shape/README.md`, `shape_measures.csv`, `shape_distributions.npz` (not the `_blind` files)
- `data/channel_dns/hoyas_jimenez_Re950.prof` and `Re2000.prof`, `hoyas_jimenez_Re950.bal.kbal` and `Re2000.bal.kbal`
- `data/homogeneous_shear_rogers_moin1987/hom23uU.dat` (first 25 lines)
- `reports/turbmom_ops/ideas/round_1/datapack.txt`
- `tools/b1d_row_guard.py` (run; it reads `frozen_inputs.json` itself)

I listed file names in `reports/turbmom_ops/ideas/round_1/` and saw file names of other cards in `git status`; none was opened.

Web: two searches and two page requests for Jimenez and Pinelli 1999, abstract only. No closed flow's results seen.

Sources:
- [The autonomous cycle of near-wall turbulence, repository record](https://docta.ucm.es/entities/publication/50413496-099f-475f-bba4-1a80fbba1ad1/full)
- [Same paper, exported record with abstract](https://docta.ucm.es/rest/api/core/item/50413496-099f-475f-bba4-1a80fbba1ad1/export/endnote)

# SCRATCH
Two directories of my own, `milo.UkRuzG` and `milo.4PmiBQ`, both removed. I deleted the first one too early: its last script, for question 6, had failed and the same command removed the folder. I rebuilt that part from the closed-form solution, and that became the second code for the table and the wedge shares. No process of mine is left; nothing of others was touched.
