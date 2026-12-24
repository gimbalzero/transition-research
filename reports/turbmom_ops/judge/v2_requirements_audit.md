JUDGE REPORT  mode=AUDIT  item=V2 requirements  commit=a1a2b3e
VERDICT: UPHELD WITH LIMITS. The HOM25 reading is right and it excludes two classes in that flow. The "missing structure" (section 4, item 4) is not earned.

FINDINGS
1. **Data: sound.** The log replays.
   - The file is the simulation's own table, so there is no digitising error. Signs, production, `b_ij` and the sheet's return tensor (`PHI = 2d - slow`) all agree.
   - The budget closes to 1e-5 of the dissipation. The listed time derivatives match the stress changes within 2%.
   - My own code gives rate ratios 4.32, 5.58, 6.00, 6.17, 5.09 and angles 19.3 to 23.5 degrees at St 8 to 16.
   - Noise of the size of the components that should vanish moves the ratio by up to about 8% and the misfit by about 0.03.
2. **limits. R7's size depends on the definition.** SSG- and Rotta-type closures with isotropic dissipation lump dissipation anisotropy into the slow term. For that sum the angle is **8.6 to 11.5 degrees** and the misfit **29 to 38%**. The sign stays, the size halves. "62 to 73% of it" is a ratio of norms; in squares it is 39 to 53%.
3. **limits. Strong window dependence.**

   | St | Ratio | Slow-term angle |
   |---|---|---|
   | 2 | 0.1 | +5 |
   | 4 | 1.2 | -7 |
   | 6 | 2.9 | -15 |

   At St 4 (S k/ε = 15) the lumped term is coaxial within 1 degree. The effect belongs to the late streak state, where `-uv/k` is 0.20 to 0.22, not to our 0.28 to 0.33.
4. **limits. R6 omits the spanwise rate.** It runs from -0.5 to +0.4. Against `b_11` alone the ratio is 6.0 to 7.9, against `b_22` alone 3.1 to 5.3.
5. **limits. R6 and R7 are not independent.** For a coaxial slow term, its shear rate must lie between its rates for `b_11` and `b_22`. That is one measurement seen twice.
6. **Inference 1 is right:** an isotropic function of b alone is coaxial with b, whatever its coefficients. **What escapes:** dependence on dissipation anisotropy, on the mean gradient or on history. "Any function of the stress alone" must stay that narrow.
7. **Inference 2 is right:** (i) alone excludes one rate per unit time with isotropic return; all four rates would be equal. It does not exclude one shared *distribution* of lives with an age-dependent rate.
8. **decides. "Needs direction, probably size, and non-isotropic return" is not earned.** I ran renewal with isotropic return in this shear to St 16:

   | Ending rate | Ratio | Angle |
   |---|---|---|
   | equal | 1.0 | 0 |
   | `3 n·R·n / R_ii` | 1.4 to 1.6 | -3 |
   | age only, falling with age | 2.2 to 2.6 | -4 to -6 |
   | size only, rising as (k/k0)^(2/3) | 0.8 | +2 |

   - **Earned:** the net nonlinear effect removes shear stress faster than streak anisotropy.
   - **Not earned:** direction (age did better), size (this form went the wrong way), and non-isotropic return as a necessity. None of my trials reached 4.3, so it is suggested only.
   - The direction law **fails** R6 and R7 in this test; the page says "-" and "p possible".

9. **Table, nine rows sampled.** R4, R8, R11 and R14 match their files. Exceptions:
   - **R17 (limits):** graded "one assumption". The listed numbers are `1/Ceff`: they leave out the `u_θu_z` term and neglect transport. "2Ω k/ε" was noticed after the fact and is poor at Re_τ0 180 and 500. It is model-dependent.
   - **R19 (limits):** a "required extra rate" within a local loss-rate model, so also D rather than M1.
   - **R10 (limits):** +0.037 and +0.039 are exit differences. The rotating cases already *enter* 0.054 and 0.052 lower, so the change along the duct is about 0.09. "No growth with Ω/D" compares two ducts with different strain.
   - **R21 (limits):** screen-grade, and it includes transport and rapid pressure. The page's warning covers only R17 to R20.
   - **R15 (minor):** its source test is a frozen FAIL; the page does not say so.

   I saw no friction score or held-out value in the page.

MAY CLAIM: in one low-Reynolds, very-high-shear simulation, the late slow term is not coaxial with the stress, and equal-rate isotropic return is excluded.
MAY NOT CLAIM: these sizes at S k/ε 3 to 6; that direction or size is required; R17 or R19 as measurements.
NOT CHECKED: the 1990 paper itself; box-size effects; R1 to R3, R5, R9, R12, R13, R16, R18, R20, R22; most of the forms table; row overlap against `rows.json`. My renewal runs used one grid and step and are screen-grade. No scores, vault, injection or run-2 file was opened. Worktree removed.
