# Princeton Superpipe: friction factors and mean velocity profiles (McKeon et al. 2004)

Source: B. J. McKeon, J. Li, W. Jiang, J. F. Morrison & A. J. Smits, "Further observations on the mean velocity
distribution in fully developed pipe flow", J. Fluid Mech. 501, 135-147 (2004), doi:10.1017/S0022112003007304.
Data files: Princeton Gas Dynamics Lab, https://smits.princeton.edu/mckeon (one text file per survey, downloaded
2026-12-10 into data/sources/superpipe_mckeon2004/, gitignored, together with the paper PDF from the same page).
`make_superpipe.py` converts them to `friction.csv` (one row per file) and `profiles.csv` (57 points per profile).

Facility: smooth honed pipe, D = 129.36 mm, compressed air at 1-187 bar, Re_D = 7.4e4 to 3.57e7. lambda from the
measured pressure drop and flow rate; u_tau from the pressure drop (so Re_tau = R+ is a measured quantity, not a
fit). Profiles: Pitot probe with the McKeon & Smits (2002) static-pressure correction and the Princeton Pitot
corrections (McKeon et al. 2003). Files "Na..Nd" at surveys 4 and 6 are the same run with different Pitot
probes (a: 57 points, nearest the wall; taken here as the 0.3 mm probe, the data page lists 0.3 mm as the main
probe and 0.5/0.9/1.8 mm at selected Re); single files (8-26) are the 0.3 mm probe. Survey 16 (Re_D about 2.3e6)
is linked on the page but the link is dead: not available.

How lambda was reduced (added 2026-12-20, D88 rev 1; target values unchanged): the sentence above ("from the
measured pressure drop and flow rate") is not confirmed for these files. McKeon, Zagarola & Smits (2005, JFM 538,
section 2) state that for the Superpipe friction factors "the average velocity must first be found by integration
across the pipe area" of the Pitot profile, with Spalding's profile (kappa 0.42, B 5.6) near the wall
(reports/turbmom_ops/prior_art_reports/d88_superpipe_before.md). If that holds for the 2004 files, lambda rests on
the Pitot profile and its static-pressure correction, and U_b from the profile matches sqrt(8/lambda) by
construction (D88 T1: within 0.21%). McKeon et al. (2004) do not describe the step; the u_tau from the pressure drop
is not in question.

Definitions: Re_D = U_bar D/nu; lambda = 8 (u_tau/U_bar)^2 = Darcy friction factor; Re_tau = u_tau R/nu (the
files' "Karman number"); profile columns y/R, y+, U+, U_CL+ - U+.

| survey | Re_D | Re_tau | lambda |
|---|---|---|---|
| 4 | 7.43e4 | 1825 | 0.019277 |
| 6 | 1.45e5 | 3328 | 0.016950 |
| 8 | 2.34e5 | 5109 | 0.015255 |
| 9 | 3.10e5 | 6617 | 0.014616 |
| 10 | 4.11e5 | 8536 | 0.013814 |
| 11 | 5.37e5 | 10914 | 0.013223 |
| 12 | 7.54e5 | 14849 | 0.012425 |
| 13 | 1.03e6 | 19778 | 0.011777 |
| 14 | 1.35e6 | 25279 | 0.011283 |
| 15 | 1.80e6 | 32870 | 0.010731 |
| 17 | 3.11e6 | 54530 | 0.0098699 |
| 18 | 4.46e6 | 76478 | 0.0093998 |
| 19 | 6.11e6 | 102200 | 0.0089461 |
| 20 | 7.81e6 | 127920 | 0.0085933 |
| 21 | 1.03e7 | 165700 | 0.0082588 |
| 22 | 1.37e7 | 216980 | 0.0080053 |
| 23 | 1.83e7 | 284260 | 0.0077146 |
| 26 | 3.57e7 | 530030 | 0.0070443 |

Uncertainty and spread (from the paper): velocity +-0.3%, U+ +-0.57% (p. 142: "The experimental errors for U and
U+ were estimated to be about", no confidence level given; the 95% this file stated before 2026-12-21 was a mistake); the ZS 0.9 mm data reprocessed
(table 1 of the paper) give lambda within about 1% of these at matched Re_D (e.g. 0.0071 at 3.53e7). Log law
fitted by the authors: kappa = 0.421 +- 0.002, B = 5.60 +- 0.08 over 600 < y+ < 0.12 R+ (310e3 <= Re_D <= 13.6e6).
Roughness: the authors find no roughness effect up to Re_D 13.6e6 at a minimum; an apparent drop of B above
Re_D 13.6e6 (surveys 22, 23, 26) "may indicate the onset of roughness" but is within the uncertainty. Rows 22-26
are therefore flagged "possibly roughness-affected" in any scoring.

Consequence for scoring: lambda at every survey is a hard target (2% band for a pipe-friction prediction). Rows
with Re_tau <= 12055 overlap the DNS range already in the scorecard (pipe496-12055); rows above are new.
