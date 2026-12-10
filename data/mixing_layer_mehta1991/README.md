# Mehta 1991: plane mixing layers at five velocity ratios (AGARD AR-345 case SHL02)

Source: R. D. Mehta, "Effect of velocity ratio on plane mixing layer development: influence of the splitter plate
wake", Experiments in Fluids 10, 194-204 (1991). Data as distributed, unmodified, in the AGARD AR-345 (1998)
free-shear database, chapter 6, case SHL02 (https://torroja.dmt.upm.es/turbdata/agard/chapter6/SHL02/), downloaded
2026-12-10 for Result 83. Files renamed SHL02_Cnn.dat. Same facility as Bell & Mehta 1990 (SHL01).

| File | Content |
|---|---|
| SHL02_C01..C05 | similarity profiles at r = U2/U1 = 0.5, 0.6, 0.7, 0.8, 0.9; 8 stations x = 12-267 cm. Columns: zeta, U*, erf fit, u'^2/Uo^2, v'^2/Uo^2, u'v'/Uo^2, u'^2v'/Uo^3, u'v'^2/Uo^3, R_uv. No w'^2. |
| SHL02_C06 | thickness delta (cm) against x (cm) for each r, with the paper's linear fit (dashed, x 100-275 cm) |
| SHL02_C07 | streamwise development of the maximum stresses |
| SHL02_C08 | streamwise development of the velocity defect (splitter-plate wake) |
| SHL02_C09 | sigma_0/sigma against lambda = (1-r)/(1+r), with the line sigma_0/sigma = lambda |

Conventions inferred from the files (checked in Result 83, `validation/turbmom_r83_shapefree.py`):
- The erf column equals 0.5(1 + erf(zeta)) to 4 digits, so zeta = (y - y0)/delta with U* = 0.5(1 + erf((y-y0)/delta)),
  i.e. delta = x/sigma (Goertler spreading parameter). For an erf profile delta_omega = sqrt(pi) delta and the
  momentum thickness is 0.399 delta.
- C09: sigma_0/sigma = delta'/delta'_0 with delta'_0 = 1/sigma_0 = 0.0955 (= the r = 0.5 fit slope over lambda).
- Uo is taken as U1 - U2 (the r = 0.5 peak u'v'/Uo^2 is 0.011-0.012, as in Bell & Mehta's u'v'/dU^2).
- The paper states the layers are self-similar for r = 0.5-0.7 only; r = 0.8 and 0.9 carry the splitter-plate wake.
