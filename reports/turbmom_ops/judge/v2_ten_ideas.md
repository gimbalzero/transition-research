JUDGE REPORT  mode=AUDIT  item=ideas/v2_ten_ideas.md  commits=0da8d17 (list), 504139f (results), 26cf1f8 (section 6)

**VERDICT: UPHELD WITH LIMITS.** "None survives in the form tested" stands for what I checked. The common reason, as worded, is NOT UPHELD: it is false as a class statement.
**IDEA 7 (separate): SOUND KILL**, for the version tested only. Two of its supporting arguments fall.

`ten_checks.py` replays identically. My own code is in /tmp/claude-0/s/755704392552/scratchpad/judge_ten_v6eC (`g.py`, `m.py`, `w.py`, `c.py`).

## FINDINGS

**1. Common reading: a pattern, not a law (decides).**
- The budget S[(1+R)v² − R u²] is exact only without pressure, viscosity and transport.
- Counterexample: one strength with l = l₀(1 − 3.5B), B = R(1+R). It is positive at R = 0 and −1, differs at ±1/2, is gone at +1/2, and has β = 3.5. It passes all three filter conditions.
- The ten cases don't show it either.
  - At most three (1, 3, 5) fit.
  - Idea 2 carries two impulse components and fails; section 4 omits it.
  - Idea 7 keeps both legs and fails.
  - Idea 3 dies from being linear in the shear, not from having one strength.
- **Weakest true version:** "Rotation does no work, so the energy equation contains no rotation rate. A law whose only turbulence state is k (or k and a length), with coefficients that don't depend on rotation, can't respond to rotation in homogeneous shear." Exact for that class.
- Covered: constant-coefficient eddy viscosity.
- Escape:
  - eddy viscosity with strain and vorticity coefficients;
  - algebraic stress models;
  - k plus v², if the Coriolis term is kept;
  - structure tensors;
  - spectral or eddy-resolving laws that keep both components.
- Known. From memory, not looked up: Bradshaw 1969; Johnston, Halleen & Lezius 1972; Tritton 1992.

**2. The filter is a warning, not a killer (decides for its use).** I solved published models in homogeneous shear. β is for the length, at fixed dissipation length:

| Model | β at P/ε 1.0; 1.6 | Range of R at P/ε 1.0 |
|---|---|---|
| LRR-IP | 2.25; 2.86 | −0.81 to +0.23 |
| LRR-QI | 2.44; 2.95 | −0.73 to +0.22 |
| SSG | 3.52; 4.04 | −1.07 to +0.18 |

- Both LRR forms fail conditions 1 and 3. SSG passes condition 3 by 0.02 at P/ε = 1. LRR-type models are published and used for rotating flow (memory).
- The project's own fitted slope, 2.30 (Result 17), also fails 3.5. The threshold is the author's.
- "Stress (or growth)" and "β" are ambiguous. The stress slope is twice the length slope, so two readers can differ by 2.
- Conditions 1 and 2 rest on one paper: two runs per rate, low Reynolds number, energy still changing.

**3. Idea 7, redone.**
- *Confirmed with my own mode integration, for eddies with exactly no streamwise variation:* X₀ 1.485 to 1.615; R −1.44 to +0.44 and −1.38 to +0.38; β 0.41 to 0.49.
- *"Born isotropic" is misleading (limits).* Only the zero-streamwise-wavenumber slice is used.
  - With the full isotropic set, no X₀ up to 6 fits plain shear: −b₁₂ never enters 0.146 to 0.166.
  - With |k_x|/k up to 0.1 it fits and β stays 0.42 to 0.47. But energy at R = +1/2 then reaches 2.12 times its start at age 13.5, above the threshold (about 1.6). So check 1 passes only for infinitely long eddies.
  - With |k_x|/k up to 0.2 to 0.6, nothing fits.
- *Is comparing the two β right?*
  - Definition: yes. Both are l/l₀ = 1 − βRi, and Ri equals B for rotation and, to first order, for curvature.
  - Setting: no. One is local and homogeneous. The other is a secondary-source value from convex wall layers, which may include history and transport. So "14 to 24 times weaker" is not a like-for-like measurement.
  - Outcome: unchanged. The gain β is 4.6 to 10 times below 2.25 to 4.04 (local, homogeneous models). It is about 5 times below 2.30, which was fitted on curved flow and is itself pending a re-run.
- *Independent failure the page missed:* the idea is symmetric about R = −1/2, so R = −1 must give plain shear's stress.

| −b₁₂ | R = 0 | R = −1/2 | R = −1 |
|---|---|---|---|
| gain idea | 0.157 to 0.166 | 0.168 to 0.180 | 0.157 to 0.166 |
| Brethouwer 2005, St 4 onward | 0.12 to 0.16 | 0.29 to 0.32 | 0.07 to 0.11 |

  This needs no β, wall or curvature. The data are unsteady and at low Reynolds number.

**4. Section 6 does not settle idea 7 (limits).**
- *I11 is a different law.* `line/sheartime` AUDITION.md fixes the horizon, uses the whole profile's operator and no wall distance, and asks whether the disturbance width grows with height. Idea 7 solves for the life and takes its size from wall distance. I11's death doesn't count against it, and "would have to pass the same test" is wrong.
- *Results 21 and 26 are weak support.*
  - They tested two fitted factor shapes on version 1, not this one.
  - Their curved-flow numbers are marked pending because the momentum balance was wrong.
  - Result 21's N = 0.25 statement is withdrawn.
  - "Whatever its factor" was argued, not shown.
- *Contradiction:* section 6 says the factor depends on B alone. Section 2 says viscosity lowers the gain, so at low Reynolds number it doesn't.

**Why SOUND KILL:** the line was committed before the results and missed by a factor of 7. Two other comparisons agree, and no birth set I tried rescues it. **Scope:** one fixed gain, equal ages, no nonlinear exchange, homogeneous. Since the kill is earned, I name no next test.

**5. Idea 6, filaments: kill earned for a narrower object (limits).**
- The arithmetic is right. Even at −b₁₂ = 0.146, b₁₁ can't exceed about 0.107, against at least 0.163.
- "For any tangle" is **false**, and the script prints the formula without checking it. Vorticity (0, cos z, 0) is filaments along y. It gives pure streamwise jets with b₁₁ = 2/3; the formula says 1/6.
- The formula needs round, straight, uncorrelated tubes. So "eddies only swirl" describes that assumption, not filaments.
- The written line did not fire. The kill uses a wider reading chosen afterwards, which the page discloses.

**6. Idea 2, impulse: earned.** By hand, −E·p + ½p×2Ω gives growth² = S²(1−R²)/4, so 0.43 S at R = +1/2.

**7. Idea 10 (minor).** The gap argument is right. But the page then gives a split needing no chosen surface, so "the line fires" is not strictly true. That split dies for another reason.

**8. Disclosure (limits, spoils no kill).** The commits are under four minutes apart, and the author had guessed outcomes. The algebra can be checked regardless. What is lost is any claim of blind tests, and any weight on "five of ten": the author chose both ideas and lines.

## WHAT THE RESULT MAY CLAIM
> "Ten foundations were tried on paper, each in one stated form. None met the line set for it or, for filaments, the plain-shear stresses. The author had thought them through beforehand, so these were not blind tests."

> "A gain law for infinitely long eddies, with its one constant set by plain shear, responds to weak rotation about five to ten times less than standard stress models, and gives the same stress at zero absolute vorticity as in plain shear, which simulation contradicts."

> "k alone, with coefficients blind to rotation, can't respond to rotation. This is known."

## WHAT IT MAY NOT CLAIM
- "A law with only one strength can't get rotation right."
- "Stress transport is the cheapest way in."
- That circulation, filaments, gain or the others are ruled out as ideas.
- "14 to 24 times weaker" as a measured fact.
- That I11 or Results 21 and 26 killed idea 7.
- That failing the filter kills an idea.

## NOT CHECKED
- Ideas 1, 4, 5, 8 and 9 beyond reading. Idea 3: symmetry argument only.
- Bradshaw's original papers, Levinski & Cohen, and all prior art: no search made.
- Idea 7 with viscosity, walls, transport, or other age distributions. Birth sets with |k_x|/k up to 0.8: run cut by the time limit.
- LRR and SSG in a real channel. Their constants and rotating-flow use are from memory; SSG's range agrees with the project's map for the elliptic pair.
- The I11 numbers were not re-run.
- **Seen:** result pages R17, R20 (lines), R21, R26 and R28, which print older curved and rotating-flow errors. No scores, sealed, injection or stationary-shear file was opened. No benchmark row was solved, no repository file changed.
