# D51 audit: is the strict ratio bound sharp?

Pinned source: `f1c0921`. Standing queue item 7.

Replay the committed D51 check. Independently examine the gap above one using
the same scaled eddy viscosity in both jets,
`N_e(xi) = e + max(1 - xi, 0)^2`. The paper prediction to check is that
both spreading rates divided by `sqrt(e)` approach `4 log(2) / pi` and thus
the ratio approaches one. Verify the family's class hypotheses, then check the
limit by half-width shooting at two numerical tolerances. No measured profiles,
held-out cases, or calibration are used.
