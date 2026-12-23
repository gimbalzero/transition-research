# Package P3: stress as an integral over eddies of all sizes. Answer: stop

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** paper, 2026-12-23, not judged. No flow solved, no data file read, no screen run. Algebra: [integral_checks.py](v2_rival_scripts/integral_checks.py) / `.out`.
Conditions are numbered as on the [map](../b1d/what_a_rule_needs.md). The scores of versions and models were readable for this page; none is used.

## Answer
1. **I can't show that this law is outside everything already closed, so I stop, as instructed.** Each form is closed, published, or needs a whole function that nothing on the calibration list fixes.
2. **An integral over height can't help with conditions 1, 2, 3, 7 and 8, exactly.** They are homogeneous flows, where it reduces to a local law. What a single eddy does under shear and rotation is all that counts there, and that is P1's question.
3. **An integral over sizes doesn't rescue the stress-only state:** condition 8 stays at zero, and condition 4 is out of reach unless the slow term *builds* anisotropy.
4. **So P3 isn't a rival to P1.** It is P1's problem plus a transport model across the layer, which is P2's job.
5. **What is left over** is one untried form for the plain flows only (section 3). I don't recommend it.

## 1. What is already closed

| Form | On record | Why the proposed law isn't new against it |
|---|---|---|
| Kernel times the mean shear | I2, line `nonlocal`, rated N1. Exact form: Kraichnan 1987, Hamba 2005. As a closure: Villermaux 2025, Egolf, fractional derivatives. Scale-free Hilbert form: N2, benched with the line | the same object. The exact kernel is an average over the turbulence itself, so it states what must be known and doesn't close anything |
| Eddies of all sizes, number set by the exact stress | I23, rated N1: Perry & Marusic 1995 | the same sum. It gives no mean velocity, and the eddy shape is found by trial (Marusic & Monty 2019) |
| Forced linear dynamics across the layer | I10, I24, route C, S-V2-3. Hwang & Eckhardt 2020; Holford, Lee & Hwang 2024 | "each eddy responds to the mean flow over its height", done exactly. The forcing's shape is the open choice. S-V2-3 stopped on it. Solving it from the momentum balance is what the published models do; then the mean must be given |
| The same with derived triads | LRA-T, benched: log slope 1.43 to 1.93, and an unsound link between correlation and response | the only version without a chosen forcing |
| Elliptic equation for the pressure term | I17 killed; blocking field dead on first contact | an integral with an exponential kernel, by another name |
| Pressure kernel across a shear layer | D61 negative; I25 between its lines | the rapid part of the same integral |
| Two bands of sizes | I19 killed on the Couette core | the coarsest sum over sizes |
| Stress in fixed ratio to a transported energy, two walls added | Bradshaw's interaction form: fails channel and Couette together | a sum over two families of eddies |

**Also against it:** the measured kernel in the plain channel is fairly local. At Re_τ 180 the leading local form returns the mean flow to 99% (Park & Mani, from our prior-art report; another group reads its width as wide). So in the plain channel, the flow it must pass first, there may be little for an integral to add.

## 2. Three exact arguments

**E1. A uniform mean gradient makes any integral over height local.** In homogeneous turbulence with a uniform gradient (shear or strain) and rotation the kernel depends on y - y' only, so

    integral of K(y - y') S dy' = S × (integral of K)

- This holds for a kernel of any shape, and for a nonlinear law too: nothing varies with y, so the stress depends on its starting state and on the history of the gradient and Omega alone.
- Conditions 1, 2, 3, 7 and 8 are such flows. There P3 has no property that a local law lacks.
- *And rotation:* the mean momentum equation of the rotating channel doesn't contain Omega. A kernel blind to Omega gives the plain channel at every rotation rate. The kernel must know Omega, and only a law for one eddy can tell it how.

**E2. A sum over sizes, each size carrying its own stress.**
- *Condition 8 stays exactly zero.* The turbulence is symmetric about the rotation axis at every size, so rotation does nothing at any size, unless a coefficient depends on it.
- *Condition 4.* **Assumed:** the rapid term is linear in the stress of each size, with the same constants at every size. Then it sums to the usual term. The slow part may be any tensor; its share of production is s. Plain shear (condition 1) then gives

      share of the pipe's source cancelled at N = 1  =  0.655 - 0.25 F_D - 0.23 F_E,      F = s + 2(1 - ε/P) b

  D and E stand for uu - vv and uu + vv. A is in the 0.655, with u_r u_θ = 0, as in the map's T3.
  - With no slow part at all the share is 0.54 to 0.62. A slow part that reduces anisotropy lowers it.
  - A share of 0.95 needs a slow part that builds anisotropy, at about 3.5 times P/k. I know of no reason for that.
  - *Scope:* the 0.95 is our own reading, with transport left out. This extends T3 to a sum over sizes, and is no limit on the pipe rows.

**E3. A sum over sizes, each with its directions, its own lifetime and isotropic rebirth.** -uv/k of a sum is an energy-weighted mean of the parts. Each part is at most 0.281, so the sum is too. Condition 1 needs 0.28 to 0.33. This is condition 13, and sizes don't lift it.

**What passes all three:** sizes with directions and a loss that depends on direction, or full triads. The first is statement N, dead for the pipe (S-RENEW). The second is LRA-T.

## 3. The one form I didn't find on record

Eddies of height h carry `τ_h = A q_h² G(y/h)`, make energy from the shear averaged over their own height, and lose it at `C q_h³/h`:

    q_h = (h/C) <S>_h,      <S>_h = integral of G(y/h) S dy/h,      τ(y) = A × integral of (dh/h) G(y/h) q_h²

It is a mixing length averaged over eddies. Momentum then gives the mean flow, so it isn't kinematic like I23. *Not checked by a prior-art search; close relatives are likely.*

| It needs | What fixes it |
|---|---|
| strength, √A/C | the channel's log slope |
| **shape G, a whole function** | **nothing.** In a log layer κ = √A m^1.5/C with m = integral of G dz/z, for *any* G. Four shapes checked: all give a constant stress |
| largest eddy: half gap, gap, or in a pipe a sector | **nothing.** A77.4 records the pipe's choice as undetermined. It is also a label for which wall |
| how eddies of the two walls add | sign by symmetry in the channel; in a gap with unequal walls a rule is needed |
| smallest eddy, viscosity | channel at low Reynolds number: one number at least |

- The channel's core could be used to fit G. That is one curve used up to fit a function, and it would then say nothing about the core.
- A computed shape (most amplified eddy of the linear equations) brings back the forcing and damping of route C.
- **It gives one stress only.** Conditions 1 to 5, 7 and 8 ask for three or more.
- By your rule (stop if a choice is fixed by nothing on the list) it stops here.

## 4. The strongest reason why P1 will not work

**Direction is not what was missing; the nonlinear part is.** We have already run a model that carries *all* directions with exact shear, rotation, pressure and A, which is more than any set of tensors holds.

| Exact directions, with | Result |
|---|---|
| one lifetime, isotropic rebirth | plain shear: at most 0.281 of the 0.28 to 0.33 needed, and 0.226 for the usual lives. Pipe (S-V2-1): at N = 1, 0.36 of the stress; u_θu_z over u_r u_z 2.39, against 0.07 to 0.37 |
| the same at the simulated swirl | u_r u_θ isn't zero at any N; stress ratio 0.66 and 0.68 at N = 1 |
| lives that depend on direction | u_r u_θ over u_r u_z 0.30 (0.15 allowed) at N = 1; HOM12's effect three times too large |

P1 keeps 18 of the 27 numbers the rapid pressure needs. It can do better than these only through what it *adds*: a model for the missing 9, and a rule for how the nonlinear part turns and shortens eddies. Neither has a form from the equations.
- **Rotation doesn't turn the eddies.** Omega is absent from the equation for direction; only S and A act. It reaches the directions second-hand: it turns the velocity in each eddy, which changes how much energy each direction gets from the shear. So the new state's response to rotation hangs on the handedness terms and on the nonlinear part, the two least known pieces.
- **Then the constants.** The nonlinear part needs a return rate for the stress, one for direction, one for handedness, and perhaps their dependence on Omega. The list has plain shear, which gives three stresses and P/ε. If P1 needs the pipe or a rotating flow to set one, it isn't a prediction.
- **A warning sign to look for early:** eddies that all lie along the pipe cancel its source to within 4 to 16% (condition 4), but with an isotropic start they carry no u_r u_θ at *any* swirl. So a model that meets condition 4 this way has nothing left to set the swirl.

*What would prove me wrong:* one set, fixed on plain shear alone, that gives conditions 4 and 5 together and keeps turbulence at R = -1. S-V2-1 and S-RENEW failed with simple nonlinear parts, so this is strong evidence, not proof. **My odds that P1 passes its line: 7%.**

## 5. Limits
- "Closed" in section 1 means: killed, negative, benched or published here. Several were screens, not proofs. The record was searched by keyword and by reading the pages named; I may have missed an entry.
- E1 says nothing about walls. An integral could still matter in the 15 rows with stress near zero and in Couette flow, which nobody passes; P2 covers transport there.
- E2's size-independent constants are an assumption.
- Published work is cited from our prior-art reports, not re-read today.
