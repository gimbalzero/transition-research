# Transitional-roughness rows: how uncertain is the k_s each row is given?

For the judge (ruling: judge/D90_derivation.md, finding 7: an unstated input uncertainty, which belongs in the limit).
**No limit, centre or input is changed by this page**; a change to a frozen band is the owner's decision. Words and source
data only: no model was run and nothing was compared with one. Arithmetic:
[`turbmom_b1d_ks_spread.py`](../../../validation/turbmom_b1d_ks_spread.py) (`.log`). The effects are read on the source's
own points, so the row values were seen as data.

## Per row

The effect is slope × ln(1 + spread): how far ΔU⁺ moves on the source's own curve if its k_s is off by the spread.

| Row (surface, Re_τ) | k_s⁺ | Stated k_s, and how the source found it | Spread in k_s | Basis of the spread | Effect on ΔU⁺ | Row limit |
|---|---|---|---|---|---|---|
| Barros p05, 1200 | 5.09 | 53.0 µm (table 1); a fit on the surface's fully rough data; the method is not stated in the lines read | 6% | **none stated**; our propagation of the paper's ±0.15 in ΔU⁺ | 0.07 | 0.15 |
| Barros p15, 4776 | 8.02 | 21.0 µm, the same | 6% | the same | 0.09 | 0.15 |
| grit, 180 | 13.05 | 0.87 S_z5x5: ΔU⁺ at high k⁺ matched to the fully rough line (Thakkar et al. 2018) | 15% | the same group gave about S_z5x5 in 2017 | 0.36 | 0.3 |
| graphite, 90 | 20.0 | about (4/3) S_z5x5, matched the same way (Busse et al. 2017, fig. 3b) | 15% | **proxy**: none stated for graphite; the grit figure | 0.22 | 0.3 |
| grit, 240 | 34.8 | as grit above | 15% | as above | 0.43 | 0.3 |
| graphite, 240 | 53.33 | as graphite above | 15% | proxy | 0.48 | 0.3 |

## A second thing: what "k_s" means

This is not a spread of a measurement, and is kept apart from the table. Each source fixes k_s against its own fully rough
line, and a model built on "intercept 8.5" reads the same number against another:

| Surface | Source's fully rough line | Implied by |
|---|---|---|
| grit | ΔU⁺ = ln(0.3 k_s⁺)/0.40 | Thakkar et al. 2018, text |
| graphite | ln(0.3 k_s⁺)/0.41 | Busse et al. 2017, fig. 3b (measured by the judge) |
| Barros | about 8.0 at k_s⁺ 100 | fig. 3, read by eye by the judge; no constant in the text |

How far a model's own fully rough line lies from these depends on its smooth intercept, so it differs from model to
model. For D90's rule the judge found 0.45 (grit), 0.23 to 0.29 (graphite) and about 0 (Barros). No other model's figure
was computed.

## Limits of this page

- One second value of k_s exists, for one surface. The graphite figure is a proxy and the Barros figure is ours.
- Two-point slopes over coarse k⁺ steps; the graphite row at k_s⁺ 20 is one-sided.
- A spread in k_s is not a 95% interval. How it would combine with the parts of SPEC section 5 is not proposed here.
- Barros's own "figure ±0.15" already sets those rows' band; adding k_s would count part of it twice.
