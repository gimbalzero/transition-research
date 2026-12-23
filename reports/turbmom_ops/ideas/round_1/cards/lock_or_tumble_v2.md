GROWER REPORT  idea=lock_or_tumble, SECOND VERSION (Ines)  commit=9710c7ed (seed and first card: 15a51859)

All numbers are screen-grade. Forms F0 to F4b of the first card stand as stored. This card adds F5, F5v and a rule for forgetting that builds up. I wrote all the code anew. It reproduces the first card's homogeneous steady states to 0.001 in b.

# CARD

## Summary
- **One rule is put forward: F5**, with one set of constants: seven fitted or chosen numbers. It is the carried store of plates and arrows, with a wall screen that acts on *each plate*.
- **Blind energies for the rotating runs** are in the first table.
- **Forgetting that has to build up** can be derived without a new constant. It helps where turbulence turns over slowly. It doesn't cure the slow start of the Rogers-Moin and HOM24 runs.
- **The plate screen** cuts the ww error near the wall by about a quarter and leaves -uv as good as before. ww at y+ 10 is still twice the measured value.
- **New and unexpected: the store feeds streamwise rolls** in plain shear, where an eddy viscosity damps them. The feeding stops at a rotation of about R = +0.1.
- **Weakest point:** the rule's wall constants work only with the rule's own omega. With measured k and eps put in, the stress for y+ below 50 is wrong by 0.5 to 0.75 u_tau².

## Core (sharpened, not changed)
An eddy's push is turned by the mean flow and by pressure, and is knocked about by its neighbours. The stress is the tilt that survives. Two additions:
- **What forgetting is made of.** A neighbour can knock an eddy only once the two have met. In a freshly made random field no such acquaintance exists, so nothing is forgotten at first.
- **What a wall hides.** It hides the part of each eddy's push that points at the wall. It hides more of an eddy that is long in the directions parallel to the wall, because that eddy's image reaches further out.

## F5: the rule
Notation as in the first card. n is the plate normal, C(n) the arrow covariance, omega = eps/k of the visible k, and N the direction of grad alpha.

**Screen on each plate**
- e1 = the direction within the plate closest to N.
- **B_n = I - (1 - alpha_n) e1 e1^T, with 1 - alpha_n = (1 - alpha)^|n x N|.**
- Why this power: the image of a wave dies out with the wave number *parallel* to the wall, which is |n x N| times the whole wave number.
- What shows: R = average over plates of B_n C B_n. The visible arrow still lies in its plate, so continuity holds. The first card's screen broke that.

**Store**

dC/dt = -div_n(n' C) + G C + C G^T - omega C - chi omega K C + div((nu + c_s k/omega) grad C)

- n' = -A^T n + n (n.A n), so the plate is turned by the full gradient.
- A_n = B_n A B_n and W_n = B_n W B_n.
- G = -(A_n + 2 W_n) + n n^T (A + A_n + 2 W_n).
- K = c [l(l+1) - s²] + c_n s², as before.
- The store gains exactly the energy that the visible stress takes from the mean flow.

**Build-up of forgetting**
- **D(chi)/Dt = 3 (c + c_n) omega (1 - chi).** chi = 0 in a random field without history and 1 in any developed flow.
- Reason: a knock needs a correlation among three arrows. A single arrow, seen as a vector, forgets its direction at the rate (c + c_n) omega. Three independent arrows forget at three times that rate, and the triple correlation approaches its settled value at the same pace.
- What is assumed: that the three arrows are independent.

**Scales.** omega and alpha equations unchanged from the first card.

**Local limit (F5 local).** The shape of C is its fastest-growing eigenvector and only its energy is carried. It is tabulated once against alpha and S/omega.

**Constants: one set for every flow**

| Constant | Value | Set by |
|---|---|---|
| c, c_n | 0.19, 0.50 | plain homogeneous shear |
| C2 | 1.8333 | decay |
| kappa | 0.42 | pipe profiles (0.40 and 0.43 are worse) |
| c_s | 0.09 | **chosen** |
| C_L, C_e | 0.048, 37.2 | pipe profile at R+ 3327 |
| *computed:* C1, c_w | 1.4548, 0.0429 | the model's own steady plain shear; kappa |

The carried and the local form use the same set.

**What is lost by choosing one form**
- F4b's better pipe profile: rms 0.23 instead of 0.30 to 0.35 at the higher R+. It would cost an eighth constant.
- The a-priori use of the wall constants, see "Channel and boundary layer".

## Blind predictions for the rotating runs
Isotropic start, S k/eps = 18, chi = 0. The parentheses give the 16 to 84% range from 24 redraws of the plain-shear targets. They don't cover a wrong form.
**Not fully blind:** I knew two numbers from the conditions page, 4.4 at R = -1, St 14, and 0.60 at R = +1/2, St 8. No constant was touched because of them.

Energy over its start:

| R | St 2 | St 4 | St 8 | St 14 |
|---|---|---|---|---|
| 0 | 1.35 | 2.21 | 4.7 (4.2 to 5.5) | 16.6 (11 to 20) |
| -1/2 | 1.42 | 3.39 | 23 (17 to 29) | 131 (76 to 261) |
| -1 | 1.28 | 1.76 | 2.6 (2.3 to 2.8) | 4.8 (2.1 to 7.8) |
| -3/2 | 1.03 | 0.72 | 0.53 (0.51 to 0.55) | 0.42 (0.38 to 0.44) |
| +1/2 | 1.14 | 0.97 | 0.85, particles 0.77 (0.64 to 0.90) | about 1.0 |

State at St 4 and St 14:

| R | b11 | b22 | -uv/k |
|---|---|---|---|
| 0 | +0.27, +0.27 | -0.26, -0.19 | 0.28, 0.32 |
| -1/2 | +0.02, +0.03 | -0.03, +0.01 | 0.57, 0.44 |
| -1 | **-0.24, -0.20** | **+0.13, +0.15** | 0.19, 0.19 |
| -3/2 | -0.09, -0.11 | -0.09, -0.08 | -0.10, 0.01 |
| +1/2 | +0.17, +0.19 | -0.23, -0.23 | -0.06, 0.09 |

- Without the build-up (chi = 1), the energies at St 14 are 18, 102, 5.5, 0.50 and 1.3, and the one at R = +1/2, St 8 is 0.97.
- Against the two known numbers: at R = -1, 4.8 against 4.4. At R = +1/2 the model is **too high**, 0.77 to 0.85 against 0.60, and it wrongly recovers to 1.0 by St 14.
- **Known bias.** The nearest calibration run is the high-shear one. Run freely from its start, the model gives k 4.6 against 4.8 at St 8, and 16.0 against 11.6 at St 14. Expect the late energies to be too high by about 40%.
- **The surprising prediction stands and is firmer:** at R = -1, v² is the largest component and u² the smallest, from St 2 onward, with b22 = +0.13 ± 0.04.
- Checked twice: the energies come from the harmonic code (l ≤ 16) and from particles. They agree within 2%, except at R = +1/2, St 8 (10%).

## The slow start
**High-shear simulation (HOM25).** Removal of b by the slow and dissipation terms, in units of eps/k:

| | St 2 | St 4 | St 6 | St 8 |
|---|---|---|---|---|
| b12 measured | 0.1 | 0.6 | 1.4 | 2.3 |
| b12, model with build-up | 0.7 | 1.2 | 1.6 | 1.9 |
| b12, model without | 2.9 | 2.9 | 2.8 | 2.9 |
| mean of b11 and b22, measured | 0.7 | 0.5 | 0.5 | 0.5 |
| the same, with build-up | 0.4 | 0.8 | 1.1 | 1.3 |

- The build-up brings the right size and direction for b12. It starts too soon, and it overstates the return of b11 and b22 later.
- rms error of b in this run up to St 6: 0.036 before, 0.023 now. Later: 0.096 and 0.078.
- **Rogers-Moin and HOM24: little gain.** In HOM24 b12 at St 2 is -0.102 with build-up and -0.087 without, against a measured -0.173. There eps/k is fast, so chi is nearly 1 by St 3, while the data show hardly any forgetting until then.
- A clock running on the shear (one e-fold per three shear times) does better on those runs. I have no derivation for the three, so it is not part of the rule.
- **PARKED.** At low Reynolds number eps/k seems to overstate how often eddies knock each other. Missing: the slow pressure term over time for a plain-shear run at Taylor Reynolds number above about 100.

## The wall

**Channel and boundary layer, a priori.** C_L and C_e refitted on four channels with the measured omega (l ≤ 12). rms at y+ 2 to 50:

| Channel 1000 | -uv | uu | vv | ww | ww at y+ 10 (measured 1.26) |
|---|---|---|---|---|---|
| screen on the average (first card's kind, l ≤ 8) | 0.048 | 1.54 | 0.10 | 1.46 | 3.10 |
| **screen on each plate (F5)** | 0.052 | 1.10 | 0.03 | 1.08 | 2.67 |
| each plate, and neighbours seen through the wall (F5v) | 0.026 | 0.77 | 0.14 | 0.86 | 2.38 |

- **An eddy taller than its wall distance is hidden more.** That alone does not remove the k that carries no stress. At Re_tau 180 the predicted -uv above y+ 50 is still too small, rms 0.13.
- **F5v:** neighbours knock only with what the wall lets show, so the knock rate is multiplied by visible over stored energy. No new constant.
  - It lowers the -uv error in six of the seven flows; channel 2000 gets slightly worse.
  - vv gets worse at the higher Reynolds numbers.
  - Its pipe result is the same. It is kept beside F5.
- **With the rule's own C_L and C_e and the measured omega:** rms of -uv for y+ > 50 is 0.05 to 0.16, and for y+ 2 to 50 it is 0.50 to 0.75. The near-wall omega of the rule is not the measured one, and the constants absorb the difference.
- In the pipe solve, k near the wall is therefore too low: uu 2.9 at y+ 20.

**Pipe.** One set of constants, fitted at R+ 3327 only (kappa on all three):

| R+ | U_b+ data | F5 local | F5 carried | profile rms, local / carried |
|---|---|---|---|---|
| 3327 | 21.73 | 21.65 | 21.68 | 0.42 / 0.40 |
| 19778 | 26.06 | 25.98 | 26.00 | 0.33 / 0.30 |
| 127920 | 30.51 | 30.47 | 30.49 | 0.38 / 0.35 |

- Doubling the grid (local), or going from 130 to 220 points (carried), changes U_b+ by at most 0.15%.
- The carried run at the highest R+ stopped at a change of 3e-6 per step, not at the 1e-6 asked for.

**Limits.** Wall powers of the local form: -uv y^7.2, v² y^5.2, u² and w² y^3.2. In the carried form -uv keeps the right sign down to the wall, unlike F3. The other limits are as on the first card.

## Jets, wakes, two walls, rolls

**Rolls (condition 11).** Computed: a streamwise-constant wave on steady uniform shear, with u', roll, store and omega all free to move, rolls 6 to 20 times sqrt(k)/omega long.

| R | Stress does to the roll | Growth rate over S | Eddy viscosity instead |
|---|---|---|---|
| -1/2 | drains slightly; the Coriolis force drives it | 0.48 to 0.50 | the same |
| -0.1 | feeds slightly; the Coriolis force drives it | 0.30 | 0.28 to 0.30 |
| **0** | **feeds** | **0.04 to 0.09** | decays |
| +0.05 | feeds, Coriolis nearly cancels it | 0.002 to 0.01 | decays |
| +0.1 | feeds, Coriolis cancels it | 0 to -0.003 | decays |
| +1/4 | drains | about 0, oscillates | decays |

- **How it feeds.** The roll lifts slow fluid into streaks. The spanwise shear of the streak tilts the arrows, and the tilted arrows push the roll. At R = 0 the energy going straight from roll to eddies would damp it.
- **What it means.** A 2-D or 3-D run of a channel may grow rolls that a 1-D run can't have. That is good for condition 12 and a difficulty for reproducing 1-D answers in 3-D.
- Checked twice: l ≤ 6 and l ≤ 8 agree. A particle run confirms how the stress answers a spanwise shear of the streak (R_yz/k -0.054 in both). The growth rate itself has one code.
- Not checked: a wall, or a finite channel.

**Words and signs only, not computed**
- **Jet against wake.** Both are carried downstream, so the store lags. In a wake the shear dies while old eddies live on. -uv/k should then lie *above* what the local shear gives, and more so in the wake than in the jet, whose eddies are made where they are found. The wake should remember its body longer.
- **Two walls with unequal stress.** The store spreads from the stronger side. Where the slope is zero, the stress still has the sign of the stronger side. The point of zero stress therefore lies beyond the velocity maximum, *towards the weaker wall*.

## What is mine and what is published
- **Van Slooten & Pope and Kassinos & Reynolds** have the exact rapid particles and the random walk of the plate, with rates constant times eps/k. As described to me, their arrow has a Langevin term with random forcing. I have not read either.
- **Different here, going by that description:**
  - Arrow and plate are turned as one body at two rates. The knocks conserve energy, and loss is separate.
  - The reduction to harmonics gives 12 fixed matrices instead of particles, for flow away from walls.
  - The screen acts on each plate, with the wave-number power.
  - Forgetting builds up from chi = 0.
  - C1 is computed rather than fitted.
- **The average screen is not new.** O'Sullivan, Pecnik & Iaccarino (CTR 2012) describe the structure-based model with a partial projection (I - B) on the eddy-axis tensor. B is built from the gradient of a field that obeys L² lap(phi) = phi, with L = 0.80 max(k^1.5/eps, 0.17 (nu³/eps)^(1/4)). That is the first card's idea, applied to the eddy axis instead of the stress. I read its section 2 only.
- **On point 5 (a potential):** it fits. The model's steady shear has uu far from vv, so it can't come from a potential of the strain. No action.
- **On point 5 of the archive:** inheriting the average stress gave you -uv/q2 0.127. My form 4 of the first card reached 0.155, with share 0.96 and its own energy balance. I can't explain the difference without seeing how that run lost energy.

## What would kill what
- **F5's plate screen:** wall data split by wave direction in which long and short plates at one height are blocked equally.
- **The build-up:** a developed shear flow, suddenly changed, that also starts without forgetting. The rule says chi stays 1 there.
- **The roll result:** no growth of rolls in long-box plain shear, or growth that persists beyond R about +0.2.
- **The core:** at R = -1, v² below u².
- **Condition 3 is the form's most exposed point:** if energy at R = +1/2 keeps falling after St 8, the random turning feeds stress it should not.

## Forms tried this round: 7 (total 19 in numbers, 2 on paper)

| # | Form | Outcome |
|---|---|---|
| 13 | Build-up on the eddies' own clock, 3(c + c_n) omega | **kept, part of F5** |
| 14 | The same plus a shear clock of 1/3 S | dropped: hardly different in Rogers-Moin and HOM24, worse in the high-shear run |
| 15 | Shear clock of 1/3 S alone | dropped: better at the start, but its 1/3 has no derivation |
| 16 | Screen on each plate, equal for all plates | dropped: ww 2.53, -uv worse |
| 17 | Screen on each plate, by wall-parallel wave number, local | **kept: F5 local** |
| 18 | The same, carried | **kept: F5, the rule** |
| 19 | 17 with neighbours seen through the wall | **kept beside: F5v** |

# QUESTIONS FOR THE LIBRARIAN
1. Is there a slow pressure term over time, in plain shear at a Taylor Reynolds number above 100, on the calibration list?
2. In the record's image-term run for the log layer: was the image strength the same for all wave directions, or did it follow the wall-parallel wave number?
3. Has a feeding of rolls through the streak's spanwise shear been found here before, with any stress law?
4. How did the "average stress on a fresh plate" run lose its energy: at death of the eddy, or continuously?
5. Is an omega equation with a near-wall value of 2 nu/y² on record that needs no extra constant? It would let the wall constants serve both the solve and the a-priori test.

# COUNTS AND FILES
- **Wall-flow solves:** 233 smooth-pipe solves at the three data-pack conditions, all through the guard, never stopped. Most are repeats inside fits.
- **Decisive numbers by two codes:** rotating energies (harmonics and particles); pipe (carried and local solver, which share the turning matrices); the stress answer behind the roll result.
- **One code only:** roll growth rates, the a-priori wall table, the build-up table.
- **Not checked:** jets, wakes, two unequal walls, laminar decay, conditions 4 to 8, 12 and 14 to 16.
- **Repository files read (20):** `datapack.txt`; the changes to `grower_packet.md`; `HOM24/velocity.dat`; `LM_Channel_1000` (3 files); `hoyas_jimenez_Re180`, `550`, `2000` (`.prof` and `.bal.kbal`, 6 files); `bl_dns/vel_1000`, `2000`, `4060` and their `zpg` budgets (6 files); `tools/b1d_row_guard.py` with the row list it opens itself. The measured slow terms of HOM25 come from the first round's reading. No file on the closed list was opened.
- **Web:** one search, and one paper: [O'Sullivan et al., CTR 2012](https://web.stanford.edu/group/ctr/Summer/SP12/04.03_osullivan.pdf). Besides section 2, a keyword listing showed me some sentences on its duct-flow comparison, with no numbers. The search page also listed titles of papers on rotating flows with that model. I opened none of them.
- **Scratch:** my directory is removed. A copy of that PDF, saved by the web tool, remains in the session's own tool-results folder, outside the repository. Nobody else's files or processes were touched. The uncommitted changes in the repository's round 1 and round 2 folders are not mine.
