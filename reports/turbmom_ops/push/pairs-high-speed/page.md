# Pairs near a wall as the speed grows (Waldrada, 28 December 2026)
**JUDGED (Liutgard, [report](../../judge/push_pairs_high_speed_derivation.md), whose wordings bind): SOUND WITH LIMITS as a conditional scaling and one small proof. UNSOUND as worded: the escape (the net force on a slip is always zero; the stress by height, its sign and size decide), the cost powers of section 4, and "B decides". Tests 0 and B may not run as written.**
**HINT: one hand, unjudged, paper and two small programs. Nothing measured or fitted; no verdict on the closure.** Read at e1f691a8. **P** proof, **S** scaling, **G** guess.

## In short
1. If large swirls keep their slip near the wall, pairs have **no wall layer independent of speed and no 1/distance shear** (S).
2. The shear comes out **too weak**, drifting as 1/sqrt(ln(h/y)); the speed rise grows as sqrt(ln Re), not ln Re (S). No threshold speed.
3. All carrying that grows with speed is ride, so artefact; the strain stays bounded (S).
4. I found no exact, choice-free way to drop the ride. From the legs' own averages alone it's impossible (P).
5. A wall solve at affordable speeds can't settle this. A model layer can.
6. One escape: pairs may put a false drag on slips. Unchecked.

## 1. What speed does
*Ours before:* `push/log-layer/derivation.md` N2: a memory that feels slow velocity has no scale-free solution. New: sign, power, no slip.

**Assumed (G):** each e-fold of swirl size l above y brings slip energy A u_tau². The wall stops v, not slip, so kinematics allow this without forcing it: V² = A u_tau² ln(h/y).

**Times.** A trio needs y/u_tau; being carried across itself takes y/V. Ratio sqrt(A ln(h/y)), without limit.

**Balance (S).** Under strong ride a trio's memory is ~1/(kV). Momentum fixes the stress, so R ~ u_tau². Feeding U'R = exchange k²R²/(kV), k ~ 1/y:

    y U'/u_tau = C u_tau/V = c1/sqrt(ln(h/y)),   U(h) - U(y) = 2 c1 u_tau sqrt(ln(h/y)),   c1 = C/sqrt(A)

V scales out, so C is one number *if* the limit problem has a solution. Weaker exchange means swirls live longer, so less shear feeds them. This is Kraichnan's k^(-3/2) range carried to a wall.

**No slip.** If a slow swirl's slip follows the mean profile (G), V² = A U² int_l^L dl'/U², l = ln(y/y_v), L = ln(h/y_v). By hand (program: 1e-7):

    U = sqrt(8) c1 u_tau sqrt(L) e^(-q/2),   l/L = (1+q) e^(-q)

Again sqrt(L) overall. At fixed l the drift is only ln ln of the speed, but the shear isn't 1/y.

**Size (G).** Memory rate sqrt(own² + ride²), r = ride variance per e-fold over own rate², y_v at Re_tau/10 (a round number). y U' at mid-layer over its value without ride, r = .3 / 1 / 3:

| Re_tau | 1e3 | 1e4 | 1e5 | power of L in the rise, 1e5 |
|---|---|---|---|---|
| free slip | .77 / .55 / .36 | .70 / .47 / .30 | .65 / .42 / .26 | .76 / .66 / .59 |
| no slip | .84 / .65 / .43 | .79 / .58 / .37 | .75 / .53 / .33 | .85 / .73 / .65 |

From 1e3 to 1e5 the slope falls 11 to 27%. A true log layer: 0%, power 1.

**How it could be wrong**
- *Slip per e-fold not constant.* V² ~ L^m gives a rise ~ L^(1-m/2); m = 0 is a log layer.
- *False drag.* Pairs' force on a uniform slip a holds k.a (G C^H - C G^H): zero if C = G R, not in general under shear. If it drags, slips die towards the wall as a power, V is bounded and the wall layer is back. Strong ride pulls C to G R, so I expect the power to survive (G).
- *Swirls uniform along the stream* feel only spanwise slip.

In the exact flow the ride drops out; a possible 1/ln from no slip remains (judged, `log_layer_report_audit.md`).

## 2. Ride and strain

| Part of a swirl of size l, at height y | Size | Summed over l | |
|---|---|---|---|
| slip, uniform over the trio | u_tau | grows, ln(h/y) | artefact |
| gradients along the wall, times y | u_tau y/l | bounded | real |
| shear from no slip | u_tau/ln(l/y_v) | bounded | real |

**P:** give a trio one common random ride, or three unrelated ones with the same law. All C and G of the legs are equal; the exact exchange is 1 or cut. So a rule must read who disturbs whom. (Pairs keep .913, .767, .550 at V = .5, 1, 2, as on record; then 1.74/V.)

| Way | What stops it (record) |
|---|---|
| Averages on paths | impossible averages without a cap; memory needn't end between walls |
| `followed-swirls` | A: 1/n push; B: exact term removed by choice |
| `average-last` | nothing says who is held |
| `riding-pairs` W1, trio disturbed whole | several closings, strain missing, cost |
| Instantaneous plane average as mean | exact and choice-free, but weighs nothing in an endless plane |
| *Wall:* speeds relative to one height | a trio spans heights; which one is free |
| *Wall:* "slip" if size > c x distance | the wall gives the line, not c: a dividing size |

No proof that no way exists.

## 3. Free choices

| Choice | Forced by | Bars it? |
|---|---|---|
| Second order, bare corners | nothing: it *is* the claim | see below |
| **Two-time averages at fixed places** | nothing; paths agree at second order only | **yes** |
| **Which solution** (laminar solves too) | nothing | **yes, until a reason is given** |
| Gaussian, unrelated remote past | nothing; harmless if one settled state attracts | open |
| Steady, alike along the plane, mirror-even | assumed | open |
| Full weight per trio | exact first slope | no |
| D matched to Sig | energy per trio, possible averages | no |
| C and G solved apart | second order itself | no |
| Velocity, not vorticity | alters nothing (P: fixed linear change) | no |

**The claim:** *"Whatever disturbs one swirl of a trio disturbs the other two independently."* For a ride it **is** wrong, exactly. That bars pairs as a *final* equation; as a first candidate they can stand with this fault named.

## 4. Cost (counts, factor 3 at best)
**Steady:** 3.7 to 31 core hours at 180 (their count; its 30 turns are no longer supported). My powers: waves Re², motions Re^(2/3 to 1), ages Re^(0 to 1): Re^3.2 to Re^6.
**Copies, one table for all waves:** full simulation 21 hours at 180, power 3.35 (`few-and-rest`); 16 copies 75 to 1200. On a model net such copies still sat 8 to 16% off pairs. **Signs per trio:** no fast transforms, 1e4 times dearer.

| Highest Re_tau | 30 hours | 1000 hours |
|---|---|---|
| Steady | 180 to 350 | 320 to 1000 |
| Steady in 15 GB | 200 to 220 | same |
| Copies, one table | 60 to 140 | 170 to 390 |
| Copies, signs per trio | 40 | 70 |

## 5. Cheapest decisive test (design, not run)
**0. Drag** (minutes): made-up sheared state, pairs' own C and G, force on a uniform slip. Not dragging: section 1 stands.
**A. Given ride** (under an hour): `many-waves` size 4, loop closed, gradient and viscosity fixed, uniform ride in x and z, V = 0, 1, 2, 4, 8 of the swirls' rms without ride. p = d ln(stress)/d ln V from 4 to 8. Exact: 0. *Line:* p >= .7 as scaled; p <= .3 my balance is dead; between, no decision.
**B. Ride made by the flow** (guess: 3 hours a depth): viscosity in proportion to y, constant stress, real couplings, the same waves repeated each octave, depth h/y_b = 4, 16, 64. K = y U'/u_tau at y = 2 y_b. *Twin:* larger partners' slip at the trio's height removed; it holds a dividing size, so diagnostic only.
*Line:* **drift** if K(64)/K(4) <= .9 with the twin within 3% of 1; **wall layer** if both within 3%; else no decision. Expected .5 to .8. *Must fail:* slips fed in by hand at r = 1 give drift. First 2% in waves, motions, step; two starts.
0 and A test the parts; **B decides.**

## Not checked
A second hand; the limit problem's solution; A in pairs; B's cost; papers beyond search summaries: [ride, k^(-3/2)](https://arxiv.org/abs/1407.1828); [Kraichnan 1964, shear](https://scilit.com/publications/5f6cf0f59a8b70270d7ee4c46a2171d5); [Yoshizawa 1979](https://ui.adsabs.harvard.edu/abs/1979JPSJ...46.1354Y/abstract) reports a log profile, how the ride is treated I don't know; endless growth of slip near a wall is [disputed](https://arxiv.org/abs/2406.18711). No novelty claimed.
**Slips:** a web tool saved one PDF outside my folder by itself, the shell two long printouts; none opened.
**Files:** `drift.py`, `jlim.py`, logs.

---
## Lab book entry
### Pairs near a wall as the speed grows (Waldrada, 28 December 2026)
**Question.** Does the plain pair closure keep a wall layer that doesn't know the speed?
**Reasoning.** Momentum fixes the stress. Larger swirls bring slip V² = A u_tau² ln(h/y); pairs count it as forgetting, memory 1/(kV). Feeding against exchange: y U' = C u_tau²/V.
**Outcome.** No, if slips survive near the wall and pairs don't drag them: shear too weak, speed rise as sqrt(ln Re), with no slip too. All that grows is ride. No choice-free way to drop it found.
**Label.** HINT, one hand, scaling.
**What broke.** "The wall supplies the dividing line": only up to a free number.
**What it taught.** (1) Good answers at low speed can't vouch for pairs. (2) The claim is "independent disturbers"; a ride refutes it exactly. (3) Check first whether pairs drag a uniform slip.
