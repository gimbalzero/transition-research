# Given steady stirrers: exact gain against the forms (Eleonora, examiner, 2026-12-25)

**Seventh form: FAIL. Eighth form: PASS.** Marks of `pieces.md`, unchanged; both hold for both polarisations. The eighth's pass at a t = 6 is not wide: 12.1% against 15%.

| g = ln(mean energy / start) | a t = 3 | a t = 6 | Word |
|---|---|---|---|
| **Exact, any polarisation (primary)** | 0.7445 ± 0.0009 | 1.907 ± 0.003 | |
| Seventh | 1.251 (+68%) | 2.492 (+31%) | **FAIL** |
| Eighth | 0.728 (-2.2%) | 1.677 (-12.1%) | **PASS** |
| Exact, linear polarisation only | 0.692 ± 0.001 | 1.762 ± 0.002 | |
| Seventh / eighth against that | +81% / +5.3% | +41% / -4.8% | FAIL / PASS |

## Setup
Fixed in `setup.md` before any exact number; the forms' g were known to me. 50 weak waves, 36 triads, |a_s|² = 1/2 in every draw. Only stirrers are sampled. Polarisation moves the exact g by 7 to 8%, not the words. Tying mirror waves as partners changes nothing (checked).

## Checks
- Draw matrix against the author's triad coefficients: 2e-16. Decay without stirrers: 6e-14.
- Budget: the stirrers' gradients do the work, -2<u_i u_j d_j a_i>; carrying does none. Work 8.045, loss 2.200, change 5.844 (20 draws); closes to 3e-11.
- a² part, nu = 0: 0.3360 from draws, from a sum without draws, from the eighth's source and from the seventh's density at lag zero. **Both have the exact source.**
- Two sets of 4000 draws differ by 0.35% and 0.23% in g. Two time steps agree to 1e-6.
- **Rare draws don't rule:** the top 1% carries 2.1% of the energy at a t = 6.
- Forms: fading, memory and source lines agree with the pages. My second program gives the same g to 0.1%. Emeka's logged seventh (2.534) had coarse lags; the table has the converged value.

## Unmarked
| | a t = 3 | a t = 6 |
|---|---|---|
| Seventh, no fading | 14.3 | 28.7 |
| Eighth, no fading | 1.177 | 3.010 |
| Seventh, fading only over kept triads | 1.907 | 3.776 |
| Eighth, fading only over kept triads | 0.870 (+17%) | 2.054 (+8%) |
| Exact, Gaussian strengths | 0.742 ± 0.004 | 1.987 ± 0.014 |

- **Fading matters:** without it both forms are far too high (eighth +58%).
- **The seventh's miss isn't fading alone.** It acts with its full memory from the first instant, while the exact exchange has to build up. Cutting its lags at the time since the start (not the form) gives 0.888/2.127, 19% and 12% high. Between a t = 3 and 6 the form itself gains 1.241 against exact 1.163 (+7%). So much of its failure comes from the start.
- **The eighth falls behind later:** between a t = 3 and 6 it gains 0.949, 18% too little.
- **The eighth's pass depends on two choices of the test.** (1) As written it also fades through waves outside the set, which the exact problem doesn't contain; faded only over kept triads it would be UNDECIDED. (2) With Gaussian strengths, which its derivation assumes, it would be 15.6% low at a t = 6: UNDECIDED, within sampling error of the limit.

## What the verdict says
Given these stirrers, the eighth form as written gives the energy gain of weak waves within 15% at both times; the seventh doesn't. **It doesn't say:**
- that the eighth's memory is right: errors may cancel, and one total energy was compared, not single waves or components;
- anything about swirls acting on each other both ways, changing stirrers, shear, walls, or whether averages stay non-negative;
- which part of a form is wrong: triads treated as independent, Gaussian statistics and fading enter together;
- anything about larger sets of waves, other viscosities or strengths. The test, not the forms, held the stirrers' own memory at one.

Files: `setup.md`, `exact.py`, `checks.py/.log`, `run.py/.log`, `forms.py/.log`, `own.py/.log`. `forms.log` stopped at my time limit; `own.log` replaces its missing part. One check had a wrong factor 1/2 in itself, corrected before the exact runs.
