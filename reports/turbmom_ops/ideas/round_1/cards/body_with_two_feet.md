GROWER REPORT  idea=body_with_two_feet  commit=3bda863b13540d873763118a6d36cf7c03a4e784

From Anouk. All numbers are screen-grade. My scratch directory is removed. No repository file was touched.

**Exposure, stated first.** The seed's author had read a spinning-channel simulation paper (Brethouwer) in the second pass. I read the whole seed file, so I saw its two or three qualitative sentences about it. No form, constant or choice was shaped by such flows; the rotation form uses Coriolis kinematics only. From general background I also have loose memory of unequal-roughness channels and annuli. The kernels were fixed before I evaluated those two cases, but it is exposure.

## 1. The core restated
A large eddy is one body held at two places. Momentum enters at one foot and leaves at the other, so what crosses a plane is the sum of the loads in all bodies spanning it. For that to be true in nature:
- connected motions must carry force over their length faster than local mixing would;
- the load of each must be set by the velocity difference between its ends;
- it must fade when the parts stop being held together by shear, or when the foot's grip fails.

**What the free-body analysis gives.** Take a body whose two feet drag on the local fluid (grips g_a, g_b), with mass matrix M/4·[[1+β, 1−β],[1−β, 1+β]], renewal rate r, and newborns that add no net momentum. The mean flux is exactly

F = (U_b − U_a) / (1/g_a + 1/g_b + 4/(rMβ)).

- "Grip and strength in series" is therefore a theorem of this body, not an assumption. Checked by algebra and by random numerical solves (agree to 1e-14).
- The far end's response to a blow at the near end is (β−1)/(β+1) times the near end's: −1/2 for a uniform column with feet at its ends, 0 at β=1.

**Where I think the brief overstates.** β enters the steady mean only through the strength rMβ/4, which is positive. So in plain shear it merges with the one strength constant. The kick-back cannot make counter-gradient stress in a steady mean; it shows only in unsteady or two-point signals. Counter-gradient stress comes instead from bodies spanning different places.

## 2. Everyday picture, and what is carried or given up
Rigid struts wedged across a moving crowd, each with two feet. A strut passes a push from one foot to the other, can only push along its own line, and falls apart if nothing keeps it together.

- **Carried:** a load between two places (in F4b, also each body's own relative velocity).
- **Given up:** stress as a function of the local state at one point.

## 3. Forms

### Common notation
- n is a unit direction. From point x, a and b are distances to the feet x1 = x − a·n and x2 = x + b·n, with l = a+b. a and b run up to the first solid surface along the line, or to infinity.
- u_w is the velocity of the wall point nearest a foot, δ the foot's distance to the nearest wall.
- The grip number is X_k = |u(x_k) − u_w| δ_k / ν (Reynolds number of the thin layer beneath foot k).
- ψ = 1 / [1 + (c/X1)² + (c/X2)²]. With no wall, ψ = 1.
- Mean momentum: the term added to it is ∂_j Π_ij, with Π = −(deviatoric ⟨u_i′u_j′⟩).

### F2h / F3: span law and strut tensor (current main form)
3-D:

Π_ij(x) = (15C/16) ∫_{full sphere} dΩ n_i n_j ∫∫ da db · e|e| · ψ, with e = [u(x2) − u(x1)]·n / l

Plane channel (the exact reduction; coincides with the 3-D sum):

−⟨uv⟩(y) = C ∫_0^y dy1 ∫_y^{2h} dy2 · m|m| · ψ, with m = [U(y2)−U(y1)]/(y2−y1)

Pipe (cross-section chord at angle θ to the outward radius):

τ_t = −(C/4) ∫_0^{2π} cosθ dθ ∫∫ da db · m|m| · ψ

- In words: the stress at y is C times the sum, over all chords of the velocity profile spanning y, of the chord slope squared.
- **Constants:** C = 0.02923 and c = 61.30. Both by least squares on −uv+ of smooth-channel DNS (Hoyas–Jiménez) at Re_τ 550 and 2000, 60 log-spaced points with 1 < y+ < 0.95h. The exponent 2 in ψ was chosen among {1, 2, exponential} by looking at the fit, so it is data-informed.
- **Log layer, exact:** every chord with U = A ln y is scale-free, so the stress is constant. κ² = 6ζ(3)·C, because I = ∫_1^∞ ln³t/(t−1)² dt = 6ζ(3) (checked four ways). This gives κ∞ = 0.459.
- **Terms vanishing in plain shear:** none in the shear stress. β and the split between grip and strength are invisible there.

### F7: body strength joined along its whole length (second current form)
As F3, but e|e| becomes e·r:

r = exp[ (1/l) ∫_{−a}^{b} ln|n·S(x+sn)·n| ds ], S the mean strain rate

Plane: −⟨uv⟩ = C ∫∫ dy1 dy2 · m·g · ψ, with g the geometric mean of |dU/dy| over (y1, y2).

- Any finite quiet stretch breaks the body; a single zero of shear does not.
- **Constants:** C = 0.036691, c = 59.95, same fit data. κ∞ = 0.427 (two quadratures agree).
- The geometric mean is a chosen rule. The harmonic mean (F5, literal series strength) was the first choice, but it breaks every chord through the velocity maximum.

### F1c: local two-point law (the dynamically equivalent two feet)
A uniform column of half-length d is dynamically the same as two masses at ±d/√3.

−⟨uv⟩(y) = K · Δ|Δ| / (1 + c/X_− + c/X_+)

- Δ = U(y+d/√3) − U(y−d/√3), d the wall distance, X_± = |dU/dy|δ²/ν at the foot.
- K = κ²/ln²(2+√3), so the log law is exact. κ = 0.342 and c = 55.0, same fit data.
- **It fits badly** (section 6). It is kept because it is algebraic and predicts the opposite sign in section 5.

### F4b: carried form (body keeps its own momentum, the frame turns it). Plane flows only
Each body is born isotropic, dies at rate 1/T, and while alive obeys du′/dt = −G·u′ − 2Ω×u′ (G the mean velocity gradient, no pressure). Its second moment is

M = ∫_0^∞ (dt/T) e^{−t/T} e^{At} e^{Aᵀt}, A = −G − 2[Ω×]

For plane shear S with R = −2Ω_z/S (positive is the stabilised side):

−uv(R) / −uv(0) = 1 / [1 + 4R(1+R)(ST)²]

- **Death rate (chosen repair):** ST = 1/(1 + 2√max(−R(1+R), 0)). With plain T = 1/S the factor diverges at R = −1/2.
- **In a wall flow:** each chord of F2h is multiplied by this factor with S = m. No new constant.
- **Normals at R = 0:** uu = 3(−uv), vv = ww = −uv.
- **Not complete in 3-D:** there is no rule there for the variance at birth.
- Closed form and ODE integration agree. This is close to what I remember as rapid distortion with an eddy lifetime (Townsend, Mann), so do not treat it as new without a prior-art check.

### Exact limits

| Limit | F2h/F3 | F7 | F1c | F4b |
|---|---|---|---|---|
| Smooth wall | τ ∝ y^4.8 (computed). R7 met. DNS has y³, and at y+=1 the model gives 4e-5 against 0.001 | same grip as F2h; exponent not computed | y⁴ | as F2h |
| Zero stress | need not be at zero gradient | same | same | as F2h |
| Uniform velocity | 0 | 0 | 0 | 0 |
| Solid rotation | 0 exactly (e = 0) | 0 | n/a | n/a |
| ν → ∞ in wall flows | ψ → 0 | ψ → 0 | → 0 | → 0 |
| ν → ∞ without walls | **stress does not vanish (R5 not met)** | **same** | undefined | **same** |
| ν → 0 | pure chord law; wall layer shrinks | same | same | same |
| Galilean | yes (differences; grip uses speed relative to wall) | yes | yes | yes |
| Turning frame | no Coriolis effect, exactly | none | none | factor above |
| Unbounded uniform shear | **diverges as (largest length)²** | same | undefined | same |

- Exact and useful: the total work Π:S integrated over the flow is a sum of e|e|·(chord integral of n·S·n) = e²|e|·l ≥ 0 (F3). It is globally dissipative while locally allowed counter-gradient transport.
- The same fact means F3 fails the rolls condition.
- **Feet without walls:** any two points; F7 additionally needs shear all along the line. I have no working "inertial foothold" beyond ψ = 1.

## 4. Calibration results

**A priori on the channel** (rms error of −uv+; only 550 and 2000 were fitted):

| Form | 180 | 550 | 950 | 2000 |
|---|---|---|---|---|
| F2h | 0.066 | 0.047 | 0.044 | 0.044 |
| F7 | 0.078 | 0.051 | 0.058 | 0.060 |
| F1c | 0.181 | 0.210 | 0.252 | 0.271 |
| van Driest, κ and A refitted the same way | 0.160 | 0.218 | 0.242 | 0.245 |
| Nikuradse length with damping | 0.118 | 0.105 | 0.105 | 0.091 |

The mixing-length baselines are on measured gradients. Plain van Driest has no wake correction.

**Pipe solves with F2h** (constants from the channel only), against the superpipe points in the data pack:

| R+ | U_bulk+ model / measured | U_centre+ model / measured | profile rms U+ |
|---|---|---|---|
| 3327.5 | 22.38 / 21.73 (+3.0%) | 26.56 / 26.19 (+1.4%) | 0.56 |
| 19778 | 26.38 / 26.06 (+1.2%) | 30.50 / 30.29 (+0.7%) | 0.28 |
| 127920 | 30.49 / 30.51 (−0.1%) | 34.60 / 34.85 (−0.7%) | 0.16 |

- Two grids agree within 0.03% at R+ 180, 3327 and 19778. 127920 has one grid only.
- The 3-D strut sum, a separate quasi-Monte-Carlo code, closes the momentum balance of the solved profiles to 0.004.
- **Weakness:** from R+ 19778 to 127920 the model's slope corresponds to κ = 0.454 against 0.420 measured. The asymptote is 0.459, so it will undershoot at higher R+.

**F7 pipe solves.**
- +3.0% in U_bulk+ at R+ 19778 and +2.6% at 127920, both **unconverged** (residual 0.002 and 0.01).
- R+ 3327 was stopped by the row guard, so there is no number.

**Pipe against channel at equal stress, Re_τ 180 (condition 14, no constant involved in the geometry).** F2h solved: the pipe mixing length is shorter by 4.4, 5.0, 9.9, 13.6 and 16.0% at y+ 5, 10, 20, 30, 40. The condition asks 4–8%. The sign is right and the size is right near the wall, up to twice too large further out. On the same measured profile put into both geometries the shift is 6–12.5% (two codes agree to 0.02%). Any local law gives zero.

**Failures on calibration flows**
- **Boundary layer (a priori, Re_θ 4000 and 6500).** Outer stress far too high.
  - F2h: at y = δ it gives 0.98–1.12 against 0.06–0.07; rms 0.45–0.50.
  - F7: rms 0.22–0.25, still 1.2–1.35 against 0.72–0.78 at 0.4δ.
  - The channel fit is helped by cancellation of long chords across the centre line, which a boundary layer does not have.
- **Round wake (a priori, measured mean shape).** The spreading number (U∞/U0)·dδ*/dx comes out 0.034–0.048 (F2h) or 0.039–0.089 (F7) across the profile. Measured is 0.19 (simulation) and 0.49 (disk). That is **5 to 14 times too small** with the wall's C. Something that makes bodies in open flow stronger or more numerous is missing.
- **Log layer at moderate height (condition 15).** l/(0.401y) is 0.89–1.04 at y+ 60–200 in the pipe solves. The condition asks 1.05–1.08 at 60–100.
- **Decay:** no energy variable, so nothing is predicted.

**Conditions page**
- 1: F3 has b11 = b22 = 0 (fails). F4b has b11 +0.267 (0.212 ± 0.049, just outside), b22 −0.133 (inside), b12 −0.200 (−0.156 ± 0.010, outside).
- 2: F4b keeps the stress at R = −1 equal to R = 0 (stationary; growth is not shown).
- 3: F4b gives 0.25 at R = +0.5 and never zero. F3 has no rotation effect.
- 6 and 9: met. 10: met exactly by the chord law.
- 11: F3 fails (struts only dissipate).
- 14: sign passes. 15: fails.
- 4, 5, 7, 8, 12 and 16: not computed.

## 5. The surprising prediction
**In a layer between two walls with unequal stress, the plane of zero shear stress does not sit at the velocity maximum.** Every eddy-viscosity model puts them together.

For the invented profile U ∝ y^{1/7}(2h−y)^{0.3} (maximum at 0.645h from the y = 0 wall, so that wall is the low-stress one):

| Form | Zero stress at | Offset from the maximum |
|---|---|---|
| F2h | 0.520h | 0.125h toward the low-stress wall |
| F7 | 0.482h | 0.163h toward the low-stress wall |

- **Prediction: offset 0.14 ± 0.02 h toward the low-stress wall**, with production negative in between.
- Each number comes from two codes (grid sum and adaptive quadrature).
- The ± is only the spread between F2h and F7. It is an a priori evaluation on an invented profile with no grip and no solve.
- Other exponent pairs give 0.07–0.14h for F2h.
- F1c puts the zero at 0.689h, on the **other** side. F5 and the weakest-link rule (F8) put it at the maximum (F5 unconverged, drifting toward it). So this one measurement separates the forms.

**Thin cylinder of radius a in a wide pipe of radius R** (F2h sum; symmetric-in-wall-distance profile, so the maximum is at mid-gap; chords cannot pass through the cylinder):

| a/R | Maximum at r/R | Zero stress at r/R |
|---|---|---|
| 0.02 | 0.51 | 0.412 |
| 0.1 | 0.55 | 0.486 |

- The zero lies on the cylinder side of the maximum.
- Two sample sets agree to 0.0003.
- The limited foothold on a thin cylinder comes by itself from the small fraction of lines that hit it. No special case is needed.
- F4b gives the same zeros as F2h in both flows, since there is no rotation.

**Second, sharper for a simulation:** in an ideal log layer, half the flux at any height is carried (F2 kernel) by chords whose end heights differ by more than a factor 26, and a quarter by more than a factor 118.

## 6. Reach, extension, and what would kill it
- **Reach now:** enclosed wall flows (channel, pipe). Not free shear flows or the boundary layer's outer part.
- **Rotation:** only through F4b.
- **2-D and 3-D:** F3 and F7 are already tensor forms, a symmetric Π from line integrals along straight lines inside the fluid, so corners and steps need no new choice. The cost is a sum over directions and two distances at every point, which is heavy.
- **F2h/F3 die if** the unequal-stress zero is at the maximum or on the far side, or if the boundary-layer and wake failures cannot be mended without a new constant.
- **F7 dies on** the same, or if converged pipe solves leave more than a few percent.
- **F1c** already misses the log-layer stress by half; a zero on the high-stress side would be its only support.
- **F4b dies if** rotating homogeneous shear does not follow 1/[1+4R(1+R)(ST)²] even roughly (for the examiners).
- **The core dies if** one can show at fixed local mean state that changing the flow far away, but within one eddy length, leaves the local shear stress unchanged, or that the zero of stress never leaves the zero of gradient.

## 7. Every form tried: 21

| Form | What it was | Outcome |
|---|---|---|
| F1 | one foot at the wall, local | dropped: needs a universal U at the far foot; fit c → 0 |
| F1c | feet at d(1±1/√3), series grips | kept, fits badly |
| F1d | foot ratio free (third constant) | diagnostic: rms 0.02–0.22, ratio 0.96; dropped |
| F1e | F1c with squared grips | dropped, 0.17–0.22 |
| F1f | F1c with exponential grips | dropped, 0.17–0.22 |
| F2 | bare chord law | dropped: no wall decay (0.54 against 0.001 at y+=1) |
| F2g | literal grip ν/δ | dropped on paper: grip becomes infinite at the wall |
| F2a | grips from chord slope | dropped, rms 0.19 |
| F2b | grips from local shear, first power | dropped, 0.11 |
| F2c | chord Reynolds number, no wall distance | dropped, 0.17 |
| F2d | product of squared grips | superseded (0.042, not a series law) |
| F2e | series squared, S δ², capped at chord length | superseded: cap differs between 2-D reduction and 3-D |
| F2f | no cap | superseded: kills chords with a foot in quiet fluid |
| **F2h** | series squared, U δ | **current** |
| F3 | strut tensor | **current 3-D form of F2h** |
| F4a | Coriolis tipping moment on a strut | dropped: wrong sign (stress ∝ 1 + 1.28R) |
| F4 | carried body, T = 1/S | diverges at R = −1/2 |
| **F4b** | F4 with repaired death rate | kept, planar |
| F5 | harmonic series strength | intermediate: helps boundary layer, loses the offset |
| **F7** | geometric-mean strength | **current second** |
| F8 | weakest link (minimum) | dropped: boundary-layer rms 0.32–0.38 |

The broken assumption behind the open-flow failures is that any two points with the same chord slope make equally strong and equally numerous bodies, wherever they are. Weighting strength by the shear along the line (F5, F7, F8) halves the boundary-layer error at best and does not help the wake. I am not proposing a further repair here. **PARKED for open flows**: what is missing is a derivation of the body population (number and strength) where one side is free.

## 8. Solves and data use
**36 wall-flow solves counted through the guard**, all smooth channel or pipe:
- 5 without a usable result (1 code error, 4 stopped after solving as within 2% of a row). Their outputs are not used.
- 4 used an F7 pipe kernel with a wrong direction factor; discarded and rerun after fixing it (the fixed kernel reproduces the planar value).
- 1 further attempt was stopped before solving.

The guard's messages name rows and distances (for example "open_channel row 19"), so I saw that much about rows. The channel solves at Re_τ 180 were used only for mixing lengths, with no channel friction or bulk-velocity comparison.

**Files read (under /home/user/transition-research):**
- reports/turbmom_ops/ideas/round_1/grower_packet.md, datapack.txt, and seeds/wild_gaits_volcanology.md (whole file).
- tools/b1d_row_guard.py: I printed the whole file, more than the first 25 lines. I did not open the row inputs file it reads.
- data/channel_dns: README (head) and hoyas_jimenez_Re{180,550,950,2000}.prof.
- data/channel_dns_lm2015/LM_Channel_0180_mean_prof.txt (header).
- data/wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat.
- data/wall_budget_dns/zpg_sillero/Re_theta.{4000,6500}.prof.
- Directory listings of other packet folders. One listing showed data/homogeneous_shear_stationary, which is not on the list; I did not open it.

That is the packet, seed and data pack, the guard, and 8 data files plus 1 README.

## QUESTIONS FOR THE LIBRARIAN
1. Has a chord or two-point integral closure (stress as a double integral of velocity differences, or a bond-type or peridynamic form) been tried here? What broke?
2. Is there an earlier result on a nonlocal form failing the boundary layer or wake while passing channel and pipe?
3. Has anyone computed pipe against channel at Re_τ 181 from geometry alone?
4. Is rapid distortion with an eddy lifetime already on the ledger as tried?
5. Has the wall-velocity Reynolds number U·δ/ν been used as a damping argument, and was it objected to under Galilean invariance for moving walls?

## Questions for colleagues
- **Jonas:** the open-flow failure suggests bodies need room sideways as well as along the line. Does your all-round room give a body count near a free edge?
- **Carla:** does the round-trip test say anything about a symmetric stress built from line integrals?
- **Ines:** could your lock-or-tumble supply the missing rule for when a chord is joined, in place of my chosen geometric mean?
- **Tessa:** is there a counting argument for the 1/l⁴ body density that changes where one end is in quiet fluid?

— Anouk
