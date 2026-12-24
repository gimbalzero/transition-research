# Budget of the dissipation rate, plane channel at Re_τ 590 (Vreman & Kuerten 2014): derived ratios

A. W. Vreman and J. G. M. Kuerten (2014), *Statistics of spatial derivatives of velocity and pressure in turbulent channel flow*,
Phys. Fluids 26, 085103, https://doi.org/10.1063/1.4891624. Data: http://www.vremanresearch.nl/Chan590_S1.html, downloaded 2026-12-23. Spectral simulation, 768 × 385 × 768,
box 2π × 2 × π, averaged over 100 H/u_τ; computed u_τ 1.0001.

**The source files are not here.** Neither the site nor the file headers state a licence, so only ratios worked out from them are committed. To rebuild: put
`Chan590_S1_budget_dissrate.txt`, `_budget_tke.txt`, `_basic_mean.txt` and `_basic_rms.txt` in one folder and run `python -I make_ratios.py FOLDER`. The script checks their sha256.

## What is budgeted

A = ⟨(∂u'_i/∂x_j)²⟩ = ε/ν with ε the **pseudo-dissipation**, the same as in the other channel budgets held here:

    0 = M1 + M2 + M3 + G − 2νB + Tt + Tp + Tv

M1, M2: production by the mean gradient. M3: production by the mean gradient's own gradient. G: generation by the small scales. 2νB: destruction (`loss` below).
Tt, Tp, Tv: turbulent, pressure and viscous transport (Tv = ν A'').

## Files

`ratios.csv`, interpolated by spline to 17 heights from y⁺ 5 to 400; `make_ratios.log` holds the same table and the checks.

| Column | Meaning |
|---|---|
| `M1/loss` … `Tv/loss`, `residual/loss` | terms over 2νB |
| `P/eps`, `k*S/eps` | from the k budget and the mean profile of the same run |
| `loss*k/(A*eps)` | destruction coefficient if k/ε is the time scale (not a model's C_ε2: G is separate) |
| `Tv*y2/(nu*A)`, `M3*y2/(nu*A)` | the two terms that carry ν explicitly, in units of ν ε/y². Tv is 2 where ε ∝ 1/y |

## Checks (y⁺ 5 to 400, from the log)

- A from nine separate gradient rms values equals the k budget's dissipation/ν to the printed digits. ν A'' differentiated from the k budget agrees with Tv within 0.24% of 2νB.
- **The budget doesn't close exactly:** its sum is up to 1.3% of 2νB, and 0.6 to 1.0% at y⁺ 60 to 100. The paper says less than 1% (p. 085103-7, "the balance was less than 1% of the destruction"). The k budget closes within 0.5% of ε; the paper says 0.1%.

## Caveats

- **Near the end of the balance:** Tv, M3 and Tp are 0.1 to 0.9% of 2νB at y⁺ 60 to 100, so the residual is as large as they are. Tv is still known, because it can be differentiated from A. M3 is a product of measured
  statistics. What can't be read to better than about 1% of 2νB is a *difference*, such as G − 2νB plus the transport.
- One Reynolds number, low: y⁺ 100 is y/h 0.17, so there is no log layer to compare with, and the outer flow reaches into y⁺ 60 to 100.
- The authors state no uncertainty for single terms. Tv is inaccurate below y⁺ 0.1 (file header).

**Consequence for scoring: none.** No row is at this Reynolds number and nothing here is a target.
