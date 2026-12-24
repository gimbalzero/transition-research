JUDGE REPORT  mode=GATE  item=B1D SPEC rotation amendment  commit=a3ccc8a

VERDICT: FROZEN WITH LIMITS, once the wording below replaces it.

1. **Physics: right.** A stress model needs both the Coriolis terms and absolute vorticity; either alone leaves the answer dependent on the frame.
2. **decides: the divide is wrong.** "Without equations for the stresses" puts algebraic stress models on the eddy-viscosity side. Replace from "The Coriolis force enters" to "does not depend on the frame." (lines 121-124) by:
> "The Coriolis force enters the mean momentum of every model. A model whose stress is an eddy viscosity times the strain rate gets nothing more. Every model that gives the normal stresses separately also uses the exact Coriolis terms in its stress equations, or in those its algebraic relation is derived from, and the absolute vorticity wherever vorticity appears. This is not optional."

   In section 12, line 450, use the same division.
3. **S-A, k-ω, SST: unchanged.** The amendment (6c56800) left their sentence intact. No later change to `b1d.py` touches rotation or vorticity; the scored frame shift stays zero by default. Runs in progress are unaffected.
4. **limits: not fully neutral.** S-A and SST keep wall-frame vorticity and stay frame-dependent. That choice predates this amendment. Their inertial-frame result must stay printed beside the score, and their misses here may not be called frame-independent.

NOT CHECKED: the reference models' primary papers on frames; `b1d_second.py` line by line. No scores file opened, no row solved.
