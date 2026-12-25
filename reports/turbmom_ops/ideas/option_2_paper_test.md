# Can a simpler rule take its numbers from our own simulations?

**Verdict: it stops, on the second clause.** For the best candidate, the log-slope number can be read directly, but can't be had to about 1%. For the other two, it must also be matched.

Arithmetic: `sens.py`, `sens.log` (made-up channel).

## Choice of rule

| Kind | Log slope comes from | Read or matched |
|---|---|---|
| **Mixing length** | κ = d(l)/dy, l = √(−uv)/(dU/dy) | **read** |
| Two-equation | κ² = √C_μ σ_ε (C_ε2 − C_ε1) | C_μ read; σ_ε, C_ε1, C_ε2 matched |
| Stress transport | the same ε equation, plus pressure and diffusion coefficients | nearly all matched |

I take mixing length: one slope number, defined by simulated quantities. The price: that number *is* the slope, so nothing is predicted there. It also has no rotation response.

## Full table: ν_t = l²|dU/dy|, l = min(l_wall(y⁺), κy, λδ)

| Number | Flow and statistic | Row? | Kind | Error | d ln C_f / d ln(number) | Cost, machine-h (estimated) |
|---|---|---|---|---|---|---|
| l_wall(y⁺) up to 200, a curve (replaces van Driest's A, which would be matched) | stress-driven layer on a smooth wall | near Couette | read | about 1% in U⁺ (my estimate) | −0.3 to −0.5 for A; −0.06 to −0.10 per unit of U⁺ offset | about 75 |
| **κ** | same layer, y⁺ 200 to 830 | near Couette | **read** | sampling 1%; **systematic 3 to 6%** | 0.9 to 1.3; 0 to 0.7 with the wall curve held | **about 22,000** |
| λ | core of a flow | the flows giving it are rows | read, but one value for all flows is a choice | about 25% between flows (textbook values, from memory) | 0.08 to 0.13 | not costed |

Sensitivities: fixed Re_b, Re_τ 540 to 94,000. κ's error costs friction up to about 4% with the wall curve held, up to 8% without.

Cost: measured speed about 4 million points × steps per second (`hst_dns.md`). Assumed: box 9 y_top × 3 y_top × 3 y_top, spacing 10, 8, 5 and step 0.2 in wall units, sampling scaled from Lee & Moser's. Good to a factor of a few. Cost grows as y_top⁴ and 1/error².

## Why not 1%

- **One simulation, several slopes.** [Lee & Moser](https://arxiv.org/abs/1410.7809) (Re_τ 5186): sampling error of the slope 0.2%, fitted κ 0.384 ± 0.004. Other fit forms in Table 2: 0.363 to 0.397, some with older constants.
- **No settled plateau.** [Monkewitz](https://arxiv.org/abs/2402.14729): after his outer correction, κ wanders between 0.385 and 0.435 up to Re_τ 10,000. Even 2 to 3%, he says, needs momentum residuals ten times smaller.
- **Flows differ.** Open channel [0.375](https://www.cambridge.org/core/product/EED76653DFABE45F2EE3E9681F47A015/core-reader), which also cites 0.363 at Re_τ 2000; pipe [0.401, and 0.387 from another group](https://arxiv.org/abs/2207.06289), with no plateau at 5200.

The ±1% is one fit's error, in a published simulation of a benchmark flow: not usable here.

## Other numbers behind the slope

| Number | Kind | Error | d ln κ / d ln(number) |
|---|---|---|---|
| C_μ = (uv/k)² | read | uv/k drifts 0.249 to 0.196 with Re_τ (our notes) | 0.25 |
| C_ε2 = 1 + 1/n, from decay | matched | n = [1.25 or 10/7](https://arxiv.org/abs/2602.12501) by starting spectrum: 1.80 or 1.70, **moving κ by 18%** | 2.0 to 3.3 |
| C_ε1, from growing shear | matched | depends on [initial shear](https://doi.org/10.1017/S002211200999053X); stationary shear forces C_ε1 = C_ε2, so κ = 0 | −1.5 to −2.8 |
| σ_ε | matched | not estimated | 0.5 |
| Pressure coefficients (stress transport) | matched: only their sum is computed | not estimated | through uv/k |

## Is there any flow that gives the slope?

| Flow | Result |
|---|---|
| Uniform shear | Gives l/L_z, not l/y. From [Sekimoto et al.](https://arxiv.org/abs/1601.01646), Table II, I get l/L_z = 0.098 to 0.120. With y = L_z/3, κ = 0.29 to 0.36. Tuning the 1/3 is matching. |
| Low-speed channels | Rows, and no log layer. |
| Forced constant-stress layer, no wall | [Kwon & Jiménez](https://arxiv.org/abs/2102.04316) (with a subgrid model): l is not linear in y; the shear follows the forced layer's height. |
| Rescaled off-wall boundary | [Mizuno & Jiménez](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/wall-turbulence-without-walls/D90021F1F39A135761428C917CAA7E6B): a log law only after shifting the virtual wall. The shift is matched. (Abstract only.) |
| Minimal boxes | Usable below about L_z/3, and cheaper, but the plateau is no longer. |
| Half-channel, slip top | That is the open channel, a row. |
| **Smooth wall, constant stress, slip top, narrow box** | **Best survivor:** no free origin, no pressure gradient, not a row, κ read. Fails only on 1%: at y⁺ 200 to 830 channel slopes wander by several per cent. Doubling y_top costs about 16 times more. |

None survives.

## What would change the verdict

All three:
1. A plateau flat to 1% over a window fixed beforehand, unchanged when y_top doubles.
2. The same κ to 1% in a second flow; otherwise "the" number is that flow's.
3. Far more computing than one machine (22,000 hours is 2.5 years), or a much cheaper method without a subgrid number.

A limit of about 5% would let mixing length through, with the slope as input, not prediction.

**Not checked:** whether the constant-stress layer has a flatter plateau than channels. A brief search found no published resolved run.
