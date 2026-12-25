# Transitional-roughness rows: how uncertain is the k_s each row is given?

For the judge (rulings: [D90](../judge/D90_derivation.md), finding 7, and [the limits gate](../judge/b1d_ks_limits_gate.md)).
**Ruled:** an input uncertainty, not an input error; **not admissible as a limit** under SPEC section 5 (no source states
one), so all six limits stay (Barros 0.15, grit 0.3, graphite 0.3) and the point goes into SPEC section 13 in words.

**What this page may claim:** k_s is uncertain by an amount comparable with the limit on the **grit** rows.
**What it may not claim:** a measured spread, a 95% figure, or any graphite or Barros figure as a source's value. Words and source
data only: no model was run and nothing was compared with one. Arithmetic:
[`turbmom_b1d_ks_spread.py`](../../../validation/turbmom_b1d_ks_spread.py) (`.log`). The effects are read on the source's
own points, so the row values were seen as data.

## Per row

The effect is slope × ln(1 + spread): how far ΔU⁺ moves on the source's own curve if its k_s is off by the spread.

| Row (surface, Re_τ) | k_s⁺ | Stated k_s, and how the source found it | Spread in k_s | Basis of the spread | Effect on ΔU⁺ | Row limit |
|---|---|---|---|---|---|---|
| Barros p05, 1200 | 5.09 | 53.0 µm (table 1); a fit on the surface's fully rough data; the method is not stated in the lines read | 8% | **none stated**; our propagation of the paper's ±3.8% or ±0.15, whichever is greater (0.19 here) | 0.09 | 0.15 |
| Barros p15, 4776 | 8.02 | 21.0 µm, the same | 6% | the same | 0.09 | 0.15 |
| grit, 180 | 13.05 | 0.87 S_z5x5: ΔU⁺ at high k⁺ matched to the fully rough line (Thakkar et al. 2018) | 15% | the same group gave about S_z5x5 in 2017, from the same simulations | 0.36 | 0.3 |
| graphite, 90 | 20.0 | about (4/3) S_z5x5, matched the same way (Busse et al. 2017, fig. 3b) | 15% | **proxy**: none stated for graphite; the grit figure | 0.22 | 0.3 |
| grit, 240 | 34.8 | as grit above | 15% | as above | 0.43 | 0.3 |
| graphite, 240 | 53.33 | as graphite above | 15% | proxy | 0.48 | 0.3 |

## How weak the figures are (the judge's gate)

- **Grit:** both values of k_s come from the same simulations; the gap is mostly the choice of matching line, not
  measurement scatter. On the two highest points the judge finds 0.95 to 0.99 S_z with κ 0.41 and 0.88 to 0.91 with
  κ 0.40. At k_s⁺ 13 the source's curve bends: its two segments give 0.27 and 0.45, not one 0.36.
- **Graphite:** the 15% is borrowed from grit. Graphite's own points give 1.19 to 1.23 S_z with κ 0.40 against the stated
  4/3, so 8 to 12%. At k_s⁺ 20 the slope used is one-sided; the next segment gives 0.38.
- **Barros:** both figures carry one point's uncertainty over to a fitted k_s.
- **All six use the source's slope.** A model's response to k_s follows its own slope.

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
- The paper's own uncertainty on ΔU⁺ already sets the Barros rows' band; adding k_s would count part of it twice.

## Open question on the two G24 rows (2026-12-25; reported by Flora and Linnea while reading the shape, not checked by anybody else)
The source's Re_tau uses H - k_md = 0.939 H. Its k⁺ (75 and 100) equals 0.1 Re_tau, as if it used H; by its own definitions it would be 79.9 and 106.5. Harmless in shape mode. In k_s mode, k_s/H = 0.105 on a model half height that stands for 0.939 H
could be 6.5% low, about 0.16 in the roughness function, depending on which k⁺ the source used for its k_s. **Nothing was changed.** Before the next scored run in k_s mode somebody checks it against the source, and a change goes through the judge.
