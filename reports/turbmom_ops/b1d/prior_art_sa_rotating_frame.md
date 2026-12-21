# Prior art: S-A vorticity in rotating frames

Stage BEFORE, main b9d7847. This is a convention question, so no novelty rating is given.

**Reliability.** I could not read the primary papers. The only fetch of the NASA TMR page that worked was the GitHub mirror, and it came back through a summarising tool. Quotes marked "tool-extracted" may not be verbatim. The SU2 quotes are tool-extracted source fragments, and line numbers were not returned. I did not obtain any text from Spalart & Allmaras 1992/94, Dacles-Mariani et al. 1995, Spalart & Shur 1997 or Shur et al. 2000.

## 1. Plain S-A (1992/94)

- **Published form.** The TMR mirror defines Ω as "the magnitude of the vorticity", the square root of 2 W_ij W_ij, where W_ij is the antisymmetric part of the velocity gradient (tool-extracted). W_ij is the gradient of the velocity the solver carries.
- **What it says about frames.** The model contains no Ω' (frame rotation rate). The TMR page does not discuss relative versus absolute vorticity (tool-extracted). The 1992/94 papers are not checked.
- **Answer.** Neither (a) nor (b) is stated for the plain model. The definition is "vorticity of the velocity in the equations". The only frame statement found is on the TMR helicity variant: "not Galilean invariant ... results will be dependent on your frame of reference" (tool-extracted). That is about the helicity variant, not the plain model.
- **Frame invariance.** Curl of u_rel differs from curl of the inertial velocity by 2Ω. So plain S-A is invariant only if one of the two is fixed by convention. I did not find a statement that it is frame-invariant.

## 2. SA-R (Dacles-Mariani et al. 1995)

- **TMR.** The correction "reduces the eddy viscosity in regions where vorticity exceeds strain rate." It "should be passive in thin shear layers where vorticity and strain are very close." The production term becomes S̃ = Ω + C_rot·min(0, S − Ω) + …, and C_rot = 2 is "recommended in the references" (tool-extracted). The TMR text says nothing on frames for SA-R.
- **SU2 8.5.0.** `turb_sources.hpp` has `var.Prod += var.CRot * min(0.0, StrainMag_i - var.Omega);` under `if (options.rot) {`. The user option is `ROTATION` → `SA_OPTIONS::ROT`, with the comment "Rotation correction" (`Common/include/option_structure.hpp`).
- **Answer.** Unstated for SA-R. It inherits whatever Ω means in the base model. The primary paper is not checked.

## 3. SA-RC / SARC (Spalart & Shur 1997; Shur et al. 2000)

- **Primary text.** Not read. Spalart & Shur is Aerospace Sci. Technol. 1(5):297–302. Shur, Strelets, Travin & Spalart is AIAA J. 38(5):784–792, doi 10.2514/2.1058. The first-pass bibliography is from search results, and I found no open PDF.
- **TMR SA-RC (tool-extracted).** The rotation rate Ω' "is used only if the reference frame itself is rotating." "all derivatives should be defined with respect to the reference frame." r̃ uses strain, vorticity and Ω'. "ω_ij including a term based on Ω'." The constants are c_r1 = 1.0, c_r2 = 12, c_r3 = 1.0. Also "It is not unusual for RC implementations to ignore the time term", which is correct only for steady flow, and "the SA-RC production term can be negative."
- **Secondary sources.** ANSYS Fluent 4.19 says the variables are defined "with respect to the reference frame of the calculation, which is rotating with a rate" (tool-extracted). The OpenFOAM Journal note says the velocity and derivatives in the correction are defined in the rotating frame (via search summary, unverified).
- **Reading.** For SA-RC, vorticity and strain are relative-frame quantities. Frame rotation enters only through the explicit Ω' term in r̃, not through the S-A vorticity.
- **Shur et al. 2000 on plain S-A's frame dependence.** Not found. From memory, unverified, they point out that plain S-A is insensitive to the rotation of the frame (they use relative-frame vorticity), and that this is the failure the correction repairs. I could not check this.

## TMR on rotating frames

Only the SA-RC statement above, and the helicity-variant Galilean warning. The TMR page does not say whether the plain model or SA-R uses relative or absolute vorticity (tool-extracted).

## SU2 8.5.0 default

- **Where Ω comes from.** `CSourceBase_TurbSA::ComputeResidual` calls `Omega::get(Vorticity_i, nDim, PrimVar_Grad_i + idx.Velocity(), var);`. `Omega::Bsl` sets `var.Omega = GeometryToolbox::Norm(3, vorticity);`.
- **How Vorticity_i is set.** `CTurbSASolver::Source_Residual` calls `numerics->SetVorticity(flowNodes->GetVorticity(iPoint), nullptr);`. `ComputeVorticityAndStrainMag` in `CFVMFlowSolverBase.inl` builds it only from the velocity gradient: `Vorticity[2] = VelocityGradient(1,0)-VelocityGradient(0,1);` and so on. It has no rotating-frame or Coriolis term (tool-extracted).
- **Rotating-frame handling in the SA source.** None in `turb_sources.hpp` or `CTurbSASolver.cpp` (tool-extracted). The default is therefore the curl of whatever velocity SU2 stores.
- **Open question for you.** I did not verify whether SU2's ROTATING_FRAME stores the absolute or the relative velocity. From memory, unverified, SU2 stores absolute velocity on a rotating mesh with grid-velocity fluxes. If so, the default Ω is the curl of the inertial velocity, which would be (b)-like in a rotating frame. It would not be (a). A custom relative-velocity channel, such as a body-force Coriolis setup, would give (a). Check this before you fix the setting.

## Which setting is "the model as published"

- **Plain S-A:** ambiguous. The model is defined by the curl of the velocity in the equations, with no frame statement found. For a relative-velocity channel, (a) is the literal reading. (b) would be an extension.
- **SA-R:** ambiguous, for the same reason. I found nothing on frames, and the correction is passive in thin shear layers.
- **SA-RC:** (a), relative-frame vorticity and strain, plus the explicit Ω' term, per TMR (tool-extracted). The Shur et al. 2000 primary text is still to be checked.

## Papers to register

- Spalart & Shur 1997, Aerosp. Sci. Technol. 1(5):297–302. No open copy found.
- Shur, Strelets, Travin & Spalart 2000, AIAA J. 38(5):784–792, doi 10.2514/2.1058. No open copy found.
- Dacles-Mariani, Zilliac, Chow & Bradshaw 1995, AIAA J. 33(9):1561–1568, unverified. No open copy found.
- NASA TMR SA page: https://turbmodels.larc.nasa.gov/spalart.html (503 on my fetches). Mirror: https://tmbwg.github.io/turbmodels/spalart.html.
- SU2 v8.5.0 source: https://github.com/su2code/SU2/tree/v8.5.0, files `SU2_CFD/include/numerics/turbulent/turb_sources.hpp` and `SU2_CFD/include/solvers/CFVMFlowSolverBase.inl`.

NOVELTY: not applicable, because this is a convention question.

---
**Coordinator decision (2026-12-21, recorded before any scored F3 run; the +33% smoke at Ro 1.1 was known):**
- The relative-velocity formulation is used.
- The literal reading of "vorticity of the velocity in the equations" for plain S-A and SA-R is the relative-frame vorticity (a).
- This matches TMR's SA-RC convention, where frame rotation enters only through an explicit Ω' term.
- The F3 side column S-A ROTATION is scored with (a). The absolute-vorticity variant (b) is reported beside it as a labelled sensitivity and never scored.
- Goes to the judge in amendment 3.
