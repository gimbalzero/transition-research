# Spanwise-rotating channel: Reynolds stresses and stress budgets (Kasagi laboratory DNS database)

**Use in this project: diagnosis only.** None of these flows is a row of the 1-D benchmark; nothing is fitted to them.

## Source and terms

Turbulence and Heat Transfer Laboratory, The University of Tokyo (N. Kasagi), <https://thtlab.jp/DNS/>, free download,
read 2026-12-22. The database's terms are **not an open licence**: research use, no commercial use, and, from each file,
"All rights are reserved by the computors of each data base. No part of the data described herein may be represented or
otherwise used in any form without fully referring to this data base and the literature cited at the end of the data
base." (<https://thtlab.jp/DNS/readme.html>). **So no numbers from it are committed here**, only the script
that rebuilds the CSVs: download the five files into `data/sources/kasagi/` (gitignored) and run
`python -I data/rotating_channel_budgets_kasagi/make_data.py`. sha256 of the originals are in `make_data.log`, of the CSVs below. Anyone
using them is bound by the source's terms.

| CSV (gitignored) | sha256 |
|---|---|
| `WL1_pressure.csv` | `862981a4a2344a7925b25f5e2f60692fad09763b9c8a19b71ffb15410a7ddc7e` |
| `WL1_suction.csv` | `311ee5bb36913ced3dfa6efa5a1adaf045d87d78ef61d6b91d1bb1618d535845` |
| `WL5_pressure.csv` | `02be05af5980403daf14cd992467574f491a7be4489f18ce3a2b904e48e6bcbf` |
| `WL5_suction.csv` | `f750db7567f4a4e5a64e464dbf457dca5c91917e45253bfeda60e86539cd3aa1` |
| `WL7_wall.csv` | `797ae28cff3aa946c2d0c9ba60a20d8d3f5e12da4060307236857129ada7cc79` |
| `WL8_wall.csv` | `a4512528d4e25e0584d57acdcf028c5c0f87988bb692165c02c6216b16ffe404` |

| Case | File | Reference | Flow |
|---|---|---|---|
| WL1 | CH1221RT.WL1 | Nishimura, M. & Kasagi, N. (1996). Proc. 3rd KSME-JSME Thermal Engineering Conf., vol. 3, 77-82 | rotating, Re_tau* 150, Re_b 4750, Ro_tau 2.5 (Ro 0.159) |
| WL5 | CH122_RT.WL5 | Wu, H. & Kasagi, N. (2004). Phys. Fluids 16, 979 | rotating, Re_tau* 295.5, Re_b 10756, Ro_tau 2.5 |
| WL7 | CH12__PG.WL7 | Iwamoto, K., Suzuki, Y. & Kasagi, N. (2002). Int. J. Heat Fluid Flow 23, 678-689 (as cited by the database) | not rotating, Re_tau 150.5 |
| WL8 | CH12__PG.WL8 | the same | not rotating, Re_tau 297.9 |

Re_tau* and u_tau* are those of the mean of the two walls' stresses; h is the half gap; Ro_tau = 2 Omega h / u_tau*,
Ro = 2 Omega h / U_b, Re_b = 2 U_b h / nu.

## Files

`<case>_<wall>.csv`: one wall's half of the channel in **that wall's frame** (y from the wall, v into the fluid, so
<uv> is negative near both walls). `pressure` is the wall where rotation feeds the turbulence, `suction` the wall where
it damps it. Columns: `y_d` = y/h, `yp` = y+, `U`, `uu`, `vv`, `ww`, `uv`, then for each of uu, vv, ww, uv the budget
terms `P` mean-shear production, `R` rotation, `PS` pressure-strain (in the source's "correlation" form), `PD`
pressure diffusion, `TD` turbulent transport, `VD` viscous diffusion, `D` dissipation (negative), `res` the source's
residual. A term the source does not list is zero. Units: wall units of that wall (WL1, WL7, WL8) or of u_tau* (WL5).

## What was changed, and what was checked

`make_data.py` writes the CSVs from the downloaded files; `make_data.log` holds its checks, over 0.08 < y/h < 0.35:
the terms of each budget add to zero within 6% of the dissipation; production equals -2<uv> dU/dy and -<vv> dU/dy;
the rotation columns equal 4 Omega <uv>, -4 Omega <uv> and -2 Omega (<uu> - <vv>) with Omega from the stated Ro_tau.

- **WL5's budget tables are not in the units of its stress tables.** Every budget entry divided by the identity it must
  satisfy is 0.524, the same from production and from rotation. All budgets are divided by the median of the production
  ratio. The source does not say why.
- **The uv budget's sign** is opposite to the wall's frame in some tables; it is set by -<vv> dU/dy.
- **CH122_RT.WL4** (El-Samni & Kasagi, Ro_tau 15) is **not used**: its -<uv>+ column is the same under both walls
  normalisations and is twice what its own uu budget's production implies.

Not checked: statistical uncertainty (none is stated), and box or grid dependence. The stresses of the two rotating
simulations are not compared with Brethouwer's, whose flows are at other Reynolds numbers.

## Not found as free data

Component budgets for a curved channel or a rotating pipe: none found. Andersson & Kristoffersen's rotating channel
(AGARD AR-345, PCH22) has budgets but no separate normal stresses, so it is not used.
