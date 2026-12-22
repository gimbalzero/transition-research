# SSG/LRR-ω on the sink flow and the supersonic channel and pipe: part two, frozen before part one is opened

Coordinator's and judge's order (on c4559a0f): the wall flows are published first; these 13 rows are a named part two.
**Part two is published whatever it shows.** After the commit of this file nothing listed here changes, except for a
fault shown off the rows (and then judged). No row of part two has been solved.

## Equations
`baseline_rsm.md` sections 3, 6 and 9, as coded in `src/turbmom/b1d_ssglrr_layers.py` (classes `Sink`,
`Compressible`). Sink: exact production, all terms; ambient as SPEC section 4. Supersonic: SPEC section 4
"Supersonic flows"; pressure uniform across the layer. Printed beside, never scored: shear-only production (sink),
p + ρR_nn uniform (supersonic).

## Files (sha256)

| file | sha256 |
|---|---|
| `src/turbmom/b1d_ssglrr.py` | 283b69c3a62b22ed2e0db0b9fdad68dd254b767023acd743a7ed62dfc1fdccaa |
| `src/turbmom/b1d_ssglrr_layers.py` | f88756ff4485117fd6eebbb0b0ed43d2973263fdc9ca99f532c9dbf3cb1c7139 |
| `src/turbmom/b1d_ssglrr_layer_rows.py` | 632150db90a113235ba8986f70be9c91daf929150daf8821088fa3467d27b154 |
| `src/turbmom/b1d_rsm.py` | 680126cbea53d80b8ba462085c8d8789aae3f17b1f3665ffe288f14281606118 |
| `src/turbmom/b1d_rows_map.py` | 127344934396ce45c598782582277401568942b31a90d2b0b6e333d4f7d28ac2 |
| `tools/b1d_rsm_layers.py` | 197ae415f605d1273d9979e886523b9fb1c63da6c0136954afbf7af641ddfaec |
| `tools/b1d_rsm_rows.py` | 3c2ff8baf0f3a7d2a475ae18f2c0fcb01ed922ec68ecb1c65f7da43dcd040791 |
| `tools/b1d_rsm_answers.py` | 6c0ad82c14ca9a75a9703b210ab8a68a22eefe75dc0a4b42199652d2c4432768 |
| `tools/b1d_run_rows.py` | 41da4eef50a9a795c8a0955cf9fb849bfe22adbf9203297c84f704b9ccff5f9c |
| `tools/b1d_score.py` | 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d |
| `tools/b1d_adapter.py` | 47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3 |
| `reports/turbmom_ops/b1d/rows.json` | c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46 |
| `reports/turbmom_ops/b1d/rows_f7_f5t.json` | 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f |

## Settings
- Grids from 100 cells, doubling, at most 25600; the accepted pair by the row's limit; finer grids to 3200.
- Stretched grids, the stretching set from the starting u_τ (`stretch_for`, first cell near y+ 0.4 on 100 cells).
- Iteration tolerance 1e-7, check solve 1e-8; Newton, else the damped march and Newton again (`Problem.robust`).
- Held correction above 1e-5 (central differences, global unknowns bordered in); shift accepted below a tenth of the limit.
- Sink: domain at 3 η99 (settled to 0.1%), check domain of twice the width and twice the cells; ambient k from 2.25e-7,
  reduced tenfold until Re_θ and H both stop changing within the limit, at most eight times; ω outside 10.
- Supersonic: constant force and pressure constant as unknowns with the mass and momentum integrals; γ 1.4, Pr as the
  row (channel 0.72, pipe 0.71), turbulent Pr 0.9, Sutherland 0.41.

## Starts
SPEC section 4: ν_t = min(0.41 u_τ d, 0.09 u_τ L) and ten times that; k = u_τ²/0.3 where ν_t is above ν, falling as d²
to the wall; ω = k/ν_t. Supersonic: L = h, u_τ = (C_f,ref/2)^½ in bulk units (bulk density; a choice). Sink: L is the
layer thickness, taken as 10 K Re_θ,ref times the distance to the sink, u_τ from the momentum integral
C_f/2 = K Re_θ (1 + H) of the reference values (`b1d_rows_map.start_guess`).

## Rows (13, in 10 cases; `tools/b1d_rsm_layers.py plan`)
    000 compressible_channel: compressible_channel.Cf.CH15A
    001 compressible_channel: compressible_channel.Cf.CH15B
    002 compressible_channel: compressible_channel.Cf.CH15C
    003 compressible_channel: compressible_channel.Cf.CH3
    004 compressible_pipe: compressible_pipe.Cf.P15A
    005 compressible_pipe: compressible_pipe.Cf.P15B
    006 compressible_pipe: compressible_pipe.Cf.P15C
    007 sink: sink_flow.Re_theta.K1.5e-06 sink_flow.H.K1.5e-06
    008 sink: sink_flow.Re_theta.K2.5e-06 sink_flow.H.K2.5e-06
    009 sink: sink_flow.Re_theta.K2.75e-06 sink_flow.H.K2.75e-06

## Second code (before this file, off the rows)
`turbmom_b1d_ssglrr_layers_compare.log`: supersonic 3.2e-7 and 1.1e-7, sink Re_θ 1.6e-6 and H 3.5e-7. This covers one condition per flow; the judge's own solver adds the sink at
K 2e-6 and the channel at Mach 2 and 3.3, within 2e-5.
