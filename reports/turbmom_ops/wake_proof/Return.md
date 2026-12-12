# Can correlations drive momentum back into a mean without forcing?

## Prediction before evaluation

Use unforced incompressible flow on the periodic cube, viscosity 1/10000,
with velocity (0,V(x),W(x,y)) at time zero. Set V=cos(x+θ) and
W=2 Re[e^{iy}(1+e^{i(x+φ)})] with independent uniform θ and φ.
The two initially fluctuating waves have no prescribed alignment.
Let w_n be the W coefficient at (n,1,0). Predict at t=3

* Im E[e^{iθ} w_1 conjugate(w_2)] > 0.06, starting from zero.
* E w_0 < −0.24 and the nonlinear part of its derivative is < −0.32.
  Mean-mode energy is gaining from fluctuations even after viscosity.

Test by bounding the viscous solution against exact inviscid transport,
then by a separate finite Fourier calculation. This is a special invariant
family with no feedback from W to V. It tests phase generation and reversals
of energy exchange without a stochastic driving law.
