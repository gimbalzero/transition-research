EXAMINER REPORT  six cards  part=a  commit=3cfe122  (Hildigunn)
STATUS 23:33 UTC: set-up choices written; no run yet. Expected end about 02:00 UTC.

## Choices where lines.md leaves the set-up open (written before any run)
- Common test waves: every whole-number wave with 25<=|k|^2<=64. Stirred: 25<=|k|^2<=36, equal white power per wave, one level for all, set from a pilot so that carrier-free rms vorticity is 1.
- Time step: two-stage (Heun) with the viscous factor taken exactly; stirring added as the exact damped increment; the .01 run uses the sum of two .005 increments.
- Carrier: stream function a[cos(Kx+f1)+cos(Ky+f2)], a=S/K^2, so rms carrier vorticity = S (taken as "rms velocity gradient"). Phases uniform per draw; N draws new ones every .25.
- Flux: energy passed by small-small trios from |k|<6.5 to |k|>6.5, mean over draws.
- Decision number per net: s_F = sum of flux (carrier on) / sum of flux (off) over ages .5,.75,1,2 (.25 is left out: there R and N are P by build). Each age is printed. e = standard error over 8 batches. e<=.025 asked per net.
- s_tri: sum over small trios and the same ages of Re(T_on conj T_0), the two from independent halves of the draws, over the same with T_0 in both.
- sigma (claim D): per wave, sum over its partner pairs (carrier partners included) of max(0, -energy rate to it)/(2 its energy); "Sum sigma" = mean over small waves, over the same ages. Small-partner part printed too.
- Differ/same: judged on P against R, N, Q, Q' at both strengths, mean over nets, error = spread of nets/sqrt(nets) and batch error, the larger.
- Step 0: start Gaussian, unit energies; the stirred swirl gets noise power 2d (energy 1 uncoupled), the others none; exact = draws.
