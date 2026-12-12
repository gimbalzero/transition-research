JUDGE REPORT  mode=AUDIT  item=imported phase-correlation notes (9)  commit=1e693fa (HEAD is now 4ba218e; it adds only prior-art files, and none of the audited files differ)
VERDICT: UPHELD WITH LIMITS (overall)
Every headline number reproduces from an independent implementation, and every pair really does share the stated statistics and differ in transport. All nine notes are about the initial instant, the weak-amplitude limit or restricted ensembles, and none of them constrains a rule whose inputs are geometry, fluid properties and forcing for stationary flows.

WHAT I RAN
- tools/verify_logs.py --jobs 2 on all nine scripts: 9 OK. Running seven of the scripts directly with -I gives output byte-identical to the committed logs.
- My own scripts, in /tmp/claude-0/s/755704392552/scratchpad/judge_phase2/. They use primitive velocity with pressure projection; the authors' scripts use the vorticity or pair-kernel form.
  - j2d.py: triad dC/dt = -0.352 (claimed -44/125). Wake difference with the mean included: N=4 0.84696225, N=8 1.70158626 (claimed the same).
  - j_misc.py: exact Kelvin-mode time integration gives A -1.0000 and B 0.2800. Wake-phase dU_t(h) = 2.79975 against the formula 2.8. Γ = 24080/8019. h(1) = 116/51, and both bounds on h hold. Polarization-radius difference = 16/11.
  - j_gauss.py: 2-D Gaussian curvature E C''(0) = 0.0069428 (claimed 88/12675). 3-D cases A = 5.564738 and B = -1.344353 (claimed 2020/363 and -488/363).
  - leg.py: the two Legendre ensembles match M0..M3 and dC/dt, and C''' differs by -0.079, as the moment recursion predicts.
  - dig2.py: my own pixel digitization of Fig. 8 from the 300 dpi scan. unf 0.133/0.159/0.186, wf 0.532/0.572/0.591, sf 0.653/0.643. All within 0.007 of the committed CSV, inside the stated ±0.02.
- Read the TAM 829 scan, pp. 3-4, 11-13, 17-23. Re_m = 2000, Re_θ = 670, the factor of 5, the windows, β = 0.12/0.21/0.58 and q⁴/(εν) = 460/1500/4000 are all confirmed.

FINDINGS (most serious first)
1. **Scope, all notes.** Every counterexample is about maps from instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. The states are single Kelvin modes, few-mode 2-D fields, or Gaussian ensembles at t=0. None addresses whether the states a stationary flow actually visits are restricted enough to make such a map exact.
2. **matched_temporal_wakes.md**
   - It omits the authors' own conclusion on p.18 that the unforced wake "is not exactly self-similar after all" because the coherent fraction keeps rising. That weakens β=0.12 as a similarity constant.
   - The reservation (981ebbb) asked for "spanwise/streamwise energy markers". The note reports v'²/(2k) and the Fig. 8 fraction instead, and does not declare the change.
   - The pre-squash commits (9029332..a49f046) are not in the repository, so I cannot confirm that the Fig. 8 reading came after the reservation.
   - It is a diagnostic only, as reserved, and no prediction is frozen.
3. **polarization_wake.md**
   - Only the ε⁴ coefficient is isolated. The ε² terms in U_tt and U_ttt may already differ between the two ensembles (the note admits this), so the title's "nonlinear polarization response" is not shown to be the only difference.
   - The numerical check covers only the cos y Fourier coefficient.
4. **wake_phase_counterexample.md.** The second-harmonic stress kA²φ' is hard-coded in the script (`second_mode_shear = ...`), not computed from its streamfunction. "Checks the added harmonic" therefore overstates the check. I verified the stress by hand: it is correct.
5. **angular_triad_stress.md**
   - The Question speaks of "flux of streamwise momentum across a shear layer", but the example is homogeneous with zero mean flow, so ∂yC=0 and no mean momentum moves.
   - The extension to imposed uniform shear is not checked by the script.
6. **polarization_probes.md**
   - The section numbering skips §4.
   - "The model ingredient is therefore precise" reads as a general modelling prescription drawn from an initial-curvature Gaussian ensemble.
   - The lower bound should be stated as 1/(4(d+1)) for fixed d (taking N=d+1), relative to a per-scale variance of 1/N.
7. **angular_triad_wake.md**
   - The "wake" is a periodic cosine profile in 2-D, and the result is an initial acceleration that grows like N, with no finite-time estimate (the note says so).
   - The sign of "positive" depends on the u=-ψ_y convention, which the note does not restate.
8. **gaussian_shear_generation.md.** The t=0 Gaussian pair kernel is the exact quasi-normal (Proudman–Reid/Orszag-type) initial transfer, and this lineage is not cited. Priority is disclaimed.
9. **Data, README and papers.md**
   - The README writes τ = tU_q²/m; the paper uses U_d.
   - The Aris1956 row lacks its journal, and the Azer2005 row lacks authors and journal.
   - "Used in" entries are missing:
     - Moser1998: wake_phase_counterexample
     - Mamatsashvili2016: angular_triad_wake
     - Kassinos2001: polarization_radius
     - Hunt1990: shear_orientation_counterexample

PER-NOTE VERDICTS and the strongest statement that survives
- **shear_orientation_counterexample: UPHELD WITH LIMITS.** Equal Reynolds stress, energy and radial spectrum can come with opposite rapid pressure-strain, so no finite set of angular moments fixes the history. A remote U_y·g changes the local stress tendency on an open set.
- **wake_phase_counterexample: UPHELD WITH LIMITS.** The mean, variances and per-mode auto-energy do not fix the instantaneous width rate, even when restricted to down-gradient stress.
- **angular_triad_stress: UPHELD WITH LIMITS.** Radial spectra and the full second-order spectral tensor do not fix the nonlinear stress tendency; the odd triad phase does.
- **angular_triad_wake: UPHELD WITH LIMITS.** Packets with matched stress and matched first width rate can differ in the initial width acceleration. The selection rule says which orders allow a sign effect.
- **gaussian_shear_generation: UPHELD WITH LIMITS.** Truncating to the seeded modes can reverse the sign of the initial stress curvature, and the two conjugate routes must be kept together.
- **polarization_radius: UPHELD WITH LIMITS.** No fixed finite set of linear radial weights predicts the initial curvature exactly across these spectra.
- **polarization_probes: UPHELD WITH LIMITS**, with the same statement plus a quantitative error floor for d<N summaries.
- **polarization_wake: UPHELD WITH LIMITS**, limited to the ε⁴ coefficient.
- **matched_temporal_wakes: UPHELD WITH LIMITS**, as a diagnostic.

WHAT THE NOTES MAY CLAIM
- NS alone does not make any closure exact when it maps instantaneous mean, stress, dissipation tensor, scalar spectrum or finite moments to stress or its tendencies. Any exactness claimed for such a closure is an assumption about the attractor and belongs in the ledger.
- Two DNS temporal wakes share Re_m and have similar mean shapes at plot resolution, yet their β differs by 1.75×. A rule whose only inputs are m, ν and the far-field mean profile cannot match both.

WHAT THEY MAY NOT CLAIM
- That any rule taking geometry, fluid properties and forcing as inputs fails for stationary benchmark flows.
- Anything about late-time or finite-amplitude turbulence.
- That coherent energy, or any one scalar, predicts β.
- Priority.

REQUIRED TEXT FIXES: findings 2 to 9 above.

NOT CHECKED
- wake_proof/ and the other imported scripts (force_phase, generated_phase, stationary_feedback, wake_feedback, wake_memory), which were out of scope.
- The DOIs, checked against no external source.
- Byte-compare of the gaussian and polarization_radius logs (verify_logs OK, and my own values agree).
- The pre-squash freeze order.
