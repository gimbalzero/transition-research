JUDGE REPORT  mode=GATE  item=V2 route C  commit=26bec137
VERDICT: NOT TESTABLE as written. **DON'T RUN, no step.**

My numbers are a paper estimate: the law's *local* limit (homogeneous linear theory at the committed S k/eps, k and eps). No route C code was run.

**1. The law: a weak test, with gaps**
- *eps, k, U' are measured* (stated in section d). So the law is fed Couette's roll energy through k.
- *Solved forcing:* not unique without a smoothing rule, and none is given. "Linear in the forcing" depends on how F is written, and F is not written.
- *"One number times eps"* follows from scaling in the log layer for any law of this type. Only the outer layer tests it.
- *Not listed:*
  - What happens when the size L exceeds the gap. In Couette flow L/h is 1.5 to 3.4 (channel 0.6 to 0.8), so this choice could set the answer.
  - The model's own k need not equal the k put in.
  - c_d from decay "or" shear.

**2. Claims**
- *Identical rolls:* **sound**, for k_x = 0 at equal damping and forcing.
- *Equal log slope:* **not as stated.** The law also contains k, which differs between the flows. With U' measured, no slope is an output anyway.
- *S-V2-1 doesn't kill it:* sound. It gives no support either.

**3. Lines**
- *1(i):* **a null model passes.** "Stress = constant times k" varies by 1.35 and 1.37, inside 1.5.
- *1(iv):* **empty.** Once the stress is matched, production is matched, and the net drain equals the unresolved dissipation by the energy balance.
- *Missing line:* stress over energy. With isotropic forcing the local limit gives at most 0.227 k; the channel has about 0.28. Published work already shows this shortfall.
- *1(iii):* able to fail; the only sharp line in step 1.
- *2(i):* in the local limit Couette comes out **1.28 to 1.41 times too large** for lives of 0.15 to 1 k/eps, around the kill line of 1.33. A k-eps viscosity gives 1.44, constant times k 1.18; neither passes. Eddies larger than the gap could change this.
- *2(ii):* **undefined.** k_x = 0 has no share in a continuous spectrum; a band or box length is needed.
- *Step 3:* too weak, as the author says. "No verdict" is a likely outcome.

**4. Value**
- The question can largely be settled on paper. Linear response can turn rolls into stress by lift-up. It **cannot say why Couette has stronger rolls:** v and w at k_x = 0 receive nothing from the mean flow, so their strength is whatever the forcing assumes.
- With measured k and eps, step 2 puts the rolls' energy in by hand. It also errs toward too *much* stress, so a pass would not show that linear dynamics makes Couette's extra stress.
- Neither outcome changes the next move for the 24 moving-wall rows. A pass leads to steps the author advises against; a failure leads to stopping.
- What the rows need is a source for the rolls' v and w. This design assumes one.

**MAY CLAIM (paper):** linear dynamics alone does not supply Couette's rolls.
**MAY NOT CLAIM:** that route C fails in Couette; the local estimate is not the layer calculation.
**NOT CHECKED:** the cited papers, the cost estimate, Kasagi data. Worktree removed.
