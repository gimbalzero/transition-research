# D43 second opinion

JUDGE REPORT mode=DERIVATION item=D43 commit=b37f7d048f5737c430bf09020f76c66ffa1b6739

**VERDICT: SOUND WITH LIMITS.** The measured excess and the scoped rejection of particular wall-length forms survive. The proposed inner-layer edge and growth have no independent determination in the measured region.

## Findings

1. **The growth yardstick supplies the contrary verdict.** D43 §§4 and 5.2 use an ordinary flat-plate thickness fit (coefficient 0.37, exponent −1/5) to demand a layer thick enough to resolve at x/H=32, and estimate that same proxy to be 2–4 times the carried-stress edge. The measured length excess at x/H=32 survives both shear estimators. It rejects an R61 wall-owned branch at the sampled heights, if that branch is assumed to extend there. A branch below 0.15 H remains possible. x/H=20 is unresolved, and the Pitot velocities lack coincident stress and depend on the C_f normalization.
2. **The exact statements need domains.** E1 in §3 uses positive shear and −uv > 0, as its symbolic check assumes. E2 replaces Reynolds shear by total shear and drops C, so it needs negligible viscous shear in addition to carried stress. Its log limit requires small (y\,\partial_xP_w/\tau_w); (y\ll\delta) alone gives no pressure-gradient bound. E3's symbolic check derives the convective coefficient (\partial_x(u_\tau^2)/(2\kappa^2)) for the formal log profile. It does not bound the other terms in C or establish any physical thickness. Also E1 uses Σ, while the first S-a data-route clause uses Σ_F. Even with Σ_F=1 and Φ_m=1, a forced stress (\tau_F/\tau_w=1.44) would give R=1.20. The clause did not fire, and the script's implemented contrary outcome uses the yardstick clause.
3. **Separate the evidence by selection and uncertainty.** The step bounds used seen values. The recorded H-a exclusion sensitivity preserves the near-reattachment hump result, which has no leverage on the far-recovery edge. The Git record shows the declaration preceding the script/log commit, but cannot independently verify prior visibility. H-b is partly seen. The 6° score normalizes against a log stencil and was revised with the 0° answers in hand; a half-power profile with true R=1 scores above 1 by design. Pressure gradient and recovery history are coupled. No law prediction with a propagated uncertainty was frozen.
4. **The wall tests are conditional forms.** The roof and lip zeros come from the specified cutoff. The floor result depends on C=0, the clip and the uncertain C_p slope. The width comparison is mixed. The R61 constants are inherited model inputs, not derived here.

**What I ran.** Replayed `validation/turbmom_d43_recovery_layer.py` with pinned Python 3.12.14, NumPy 2.5.3, SciPy 1.18.1 and SymPy 1.14.0. Checked the stress balance and limit algebra, both printed C_f conventions, and the declaration history.

**What the result may claim.** A resolved excess at the sampled x/H=32 heights, a near-reattachment hump analogue, and failures of the specified wall-length forms.

**What the result may not claim.** Absence of a thinner wall layer, a unique recovery mechanism, or blind validation of a law.

**Not checked.** Source-paper C_f reference convention, unpublished LDV systematics, other stresses in C, and separate 6° audit results. I had already worked on the subsequent 6° audit and seen the public synopsis. This assessment covers the committed D43 entry and was written before opening the first judge's report.


## Differences from the first judge

The first judge's re-review of `2195184` also found SOUND WITH LIMITS. I agree on the yardstick condition, the unresolved thinner layer, and the normalization and pressure-gradient limitations. My additional findings concern the stress algebra. The E2 log limit needs a small pressure-gradient and viscous-shear contribution, the E3 code verifies only the convective contribution, and the first S-a clause mixes forced- and wall-stress normalizations. None changes the logged x/H=32 outcome.
