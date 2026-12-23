JUDGE REPORT  mode=DERIVATION  item=calibration list and the strain/vorticity ratio  commit=80ab532

**VERDICT: SOUND WITH LIMITS** for a narrower statement. "Completely free" and "the calibration list can't see rotation" (the inventor's heading) are UNSOUND.

S, W are the sizes of mean strain and absolute vorticity; R = 2Ω/S; R = -1 is zero absolute vorticity.

## 1. Is it true?
| Flow on the list | W/S = 1? |
|---|---|
| channel, pipe, plane shear | exact; undefined (0/0) at centreline and axis |
| boundary layer | thin-layer order; fails towards the outer edge, where shear vanishes |
| round wake | thin-layer order; **false on the axis** |
| isotropic decay | neither exists |

- `limits` **Wake.** From the committed profile fit plus continuity, W/S is 0 on the axis. At r/δ* 0.1 it is 0.74 (disk, x/θ 120), 0.95 (disk, 552) and 0.999 (simulation, 8000). The axis strain is weak: 0.004 to 0.04 of U/x. No stress but u' was measured in the disk wake. So it is no usable constraint, but not an exact zero.
- `minor` **Decay.** The list says isotropic. Anisotropic decay isn't on it, and would have S = W = 0 anyway.
- `minor` HOM20 makes its shear from rotation plus plane strain, so equality there is only as good as the rig.

## 2. What follows
**The ratio is the wrong label, both ways:**
- `decides` **Rotation with ratio 1.** At R = -2, W = S exactly. With SSG's linear constants at S k/ε = 5, b12 is -0.003 there against -0.157 in plain shear. The spin of the frame acts separately. Rotating channels cross this point where U' = Ω. In the rotating pipe S² - W² = -4V'V/r, zero wherever V' = 0.
- `decides` **Constants, not only functions, can be invisible.** In plain shear the S² and W² terms are equal and opposite, so a quadratic stress law shows only the difference of their two coefficients. Any constant times S² + W² + SW + WS vanishes in every listed flow, to thin-layer order.

The sound version: the listed gradients are all one tensor, plain shear, varying only in strength. Whatever vanishes for that tensor is unseen.

| Class | What the list leaves open |
|---|---|
| (a) eddy viscosity with coefficients of S, W | variation away from W/S = 1. The **value at 1** is constrained, also against S k/ε |
| (b) algebraic models | derived from constant-coefficient transport: as (c). Freely chosen functions or tensor terms: as (a) |
| (c) transport, constant coefficients | **claim doesn't apply** if each constant acts in plain shear. Terms that vanish there are the exception |
| (d) transport, coefficients of the ratio | as (a): only the departure is free |
| (e) more than the stress | same test for each constant and function; no general answer. Exact linear terms are not free |

- **Check on (c).** I varied SSG's five linear constants in plain shear at three shear numbers and three times. All five directions respond (singular values 0.46 to 0.028). One steady state gives only three.
- **Check on (d).** Multiplying g5 by 1 + c(1 - W/S) changes nothing at R = 0 and moves the R = -1/2 stresses.
- "Completely free" also ignores realisability and exact limits.
- "From the form, not the data" is false for (c): form **and** fitted constants set it.

**The earlier ruling is compatible.** It concerned five constants that all act in plain shear. The border: *given* the form, the list constrains those constants; it can't test whether they stay constant away from plain shear.

## 3. Trivial, known, or worth recording?
Short algebra, and known in substance. From memory: Spalart and Shur's correction uses S/W because it is 1 in thin shear; Craft, Launder and Suga pair cubic terms that cancel in plain shear. In the repository, `b1d/baseline_rc.md` has r* = S/W. No novelty. Worth recording as a check on proposals, not as a numbered physical condition. Safe wording:

> *Identifiability (X; boundary layer and wake to thin-layer order, wake axis excepted).* Every sheared flow on the calibration list has the mean gradient of plain shear. A term, or a coefficient's departure from its plain-shear value, that vanishes for that gradient is not set by the list. Constants that act in plain shear are constrained by it, and with the form they predict rotation. The list does not test that form away from plain shear.

## 4. What it doesn't justify
- **It doesn't reopen the sixth decision.** That was refused over misfit, constants on bounds and an unnamed broken assumption. None is touched.
- **It doesn't open the second exception; it points the other way.** SPEC allows only constants that also act without rotation, and bars sizing any that vanish without it. The free coefficients are the barred kind.
- It doesn't show that a rotating flow is needed, or that rows are out of reach.
- **To support a list change:** a judged derivation with a named coefficient of this kind; proof on the list's data that it is undetermined and matters; a form fixed beforehand, since one flow doesn't set a function; no unresolved misfit; and a judged SPEC amendment.

**Flows without rotation: part of the job.**
- Plane strain (HOM05 is held) has W = 0, the same W/S as shear at R = -1. It can set a coefficient's value at that end. It misses turning strain axes and W > S, the stabilised side.
- An axisymmetric contraction also has W = 0, but adds a third strain invariant, so it mixes two effects.
- Neither is on the list.

**MAY CLAIM:** the recorded wording.
**MAY NOT CLAIM:** that the list can't fix or see rotation; that ratio 1 means no rotation; novelty.

## NOT CHECKED
- The papers named from memory; no literature search.
- The boundary layer: order-of-magnitude argument only.
- The wake's virtual origin (set to zero) and its k/ε.
- Class (e): no model run.
- Identifiability with real errors; T-ID not rerun.
- Whether HOM05's quality would suffice.
- No closed file opened. A text search printed non-score lines from result pages.

Script: /tmp/claude-0/s/755704392552/scratchpad/judge_ratio_bigm/a.py. It returns the committed b12 ratios, 1.47 (SSG linear) and 1.19 (LRR). Its first run had a frame-spin sign error, corrected before any number above.
