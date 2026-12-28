# The exam's lines (Osburga). Committed before any form, and before any exact draw of these flows
CLOSED TO THE RIVALS. No line depends on how a form does. The exam can fail a form; it never ranks those that pass. Code: `programs/score.py`.

## Read in each cell, for the form F and for the plain pairs P (both loop closed)
- **r**, stress: <uv> closure / <uv> draws - 1.
- **de, ds**, exchange and miss per trio: d^2 = sum_t (J^a - M)(J^b - M) / sum_t J^a J^b, J = each trio's energy handover to its legs (de) or its
  rate of <uv> (ds), M the closure's, a and b the two halves. Noise drops out on average. d = sign(d^2) sqrt|d^2|.
- **dm**, memory: the same form of miss for c_k(a) = tr C_k(a) / tr C_k(0), C_k(a) = <u_k(t+a) u_k(t)^H>, lags .25 to 8, shell waves, weighted by their energy.
- Reported, no line: energy of the shell waves (rE), covariances' negative share, the twins' stress against the plain flow's.

## Errors
Statistical: jackknife over the draws' batches, on the very difference a line tests. Numerical: the largest move under the two checks (step halved,
ages doubled). e = 2 statistical + numerical. **A word needs its line to hold with e against it.**
Exact side accepted per flow: 2s of <uv> at most 1%; energy balance within 1% of the supply; halves within 4 joint s; P and W: two time steps within 3 joint s.
A closure answer accepted: solve settled (1e-6, early part of g below .5%, or the form's own stated equivalent); both checks accepted and moving r by less than .01;
energy balance from its own covariances and third moments within 1%.

## Words per cell group, per size: P, X (the three twins together, mean), W
- **Harm (all groups):** FAIL if the form's |r|, de, ds or dm is above the pairs' by more than .01, with e. (.01: the accuracy asked of the draws.)
  A fix that spoils what pairs already had is no fix.
- **The fix (P and W):** b = mean over the three twins of |r_pairs|: what pairs miss on these very waves where no rings hang together.
  gap = |r_pairs| - b on the cell. There is something to fix if gap > .01 with its error. gain = |r_pairs| - |r_form|.
  **PASS** if gain >= gap/2 with e. **FAIL** if gain < gap/2 with e. Else NO DECISION. No gap: NO GAP, only the harm line counts.
  Half is judgement, not derived: a form offered as the fix of a gap must remove most of it. In W the same b is used: the flow without the slow wave.
- A group is FAIL if any of its lines fails; PASS (P, W) if the fix line passes and no harm; "no harm" (X) if no harm line fails; else NO DECISION.

## The exam
- **Rings** (gap 1): FAILS if any P or X group fails, at either size; else PASSES if P passes at one size at least; else NO DECISION.
- **Carrying** (gap 2): FAILS if W fails at either size; else PASSES if it passes at one at least; else NO DECISION.
- **The exam:** FAILS if either fails. PASSES if both pass. Else NO DECISION. The two words are reported apart, so that a judge can see which part of a
  form holds; a form that addresses only one gap is not excused the other.
- A number a form can't give (e.g. no two-time average at fixed places) is "not given": that line can't fail it, and it is named in the report.
  A form that can't close its own loop gives no stress: NO DECISION, can't pass.

## Several answers, and answers found off the path
- Every accepted answer counts, however found: from the form's listed starts, or by following weak coupling or any other path. An answer off the
  path counts like any other.
- Each accepted answer of the form is read on its own. A group FAILS only if it fails for every one, PASSES only if it passes for every one; else NO DECISION.
- The pairs' yardstick answer is that of the lowest accepted start; if accepted pair answers differ in r by over .01, that is reported and the lines are read with each.
- No accepted answer of the form in a cell (runs away, doesn't settle, breaks its balance): NO DECISION there, reported as "no answer". It is not a pass.

## The control
Pairs with a uniform ride must come out FAIL by the harm line on P. If on the exam's own draws they don't, the exam gives no word to anyone.

## Seen before these lines
Nothing computed on the exam flows. Known: every number of the many-waves report and audit (other flows); wave and trio counts of these flows.
