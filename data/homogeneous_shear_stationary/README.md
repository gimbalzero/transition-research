# Statistically stationary homogeneous shear turbulence (DNS)

**Status: unseen by any model work. Nothing here has been compared with a model, a calibration flow or a channel; keep it
so until a use is frozen.**

## Source

Sekimoto, A., Dong, S. & Jiménez, J. (2016). Direct numerical simulation of statistically stationary and homogeneous
shear turbulence and its relation to other shear flows. Phys. Fluids 28, 035101. arXiv:1601.01646.
Database: `https://torroja.dmt.upm.es/turbdata/HST/`, file `stats/statistics/stats_HST.txt` (dated 2016-06-23),
retrieved 2026-12-23 over HTTPS; sha256 `34fe587321d1bd68dabb2ad0b8c7aab742becdb272567524910b7e0529142f8f`.

**Terms.** No licence or terms-of-use text was found (database index, statistics directory and its notes;
`robots.txt` and `LICENSE` are not there). The only condition stated: "Before final publication of a paper citing these
data, please check this site for an up-to-date reference." The arXiv copy carries arXiv's non-exclusive distribution
licence. So neither file is committed: both are in `data/sources/hst_sekimoto2016/` (gitignored), and only dimensionless
ratios are here. The authors were not contacted.

## Files

- `runs.csv`: one line per database run (96), from the file.
- `paper_tables.csv`: the paper's Table II (p. 15) and Table III (p. 25), typed from the page images; no digitised figure.
- `make_data.py`, `make_data.log`: the generator and its checks.

## Definitions

x streamwise, y along the shear, z spanwise; U = S y; <uv> < 0. q^2 = <u_i u_i> = 2k. b_ij = <u_i u_j>/q^2 - delta_ij/3
(the paper's definition, p. 15; its Table III caption prints the fraction as a product, a misprint). b13 = b23 = 0 by
symmetry and are not listed by the source. Box: A_xz = Lx/Lz, A_yz = Ly/Lz; Re_z = S Lz^2 / nu.

| column | from |
|---|---|
| `Re_lambda`, `Sq2_over_eps_column` | the file's own columns (they look like averages of instantaneous values: they need not equal the same ratio of the means) |
| `Sk_over_eps` | S q^2 / (2 eps) from the file's u, v, w and dissipation (ratio of means; k, **not** q^2) |
| `P_over_eps` | -<uv> S / eps from the means |
| `b11, b22, b33, b12` | from the file's u, v, w, -uv |
| `dx_over_eta, ...` | the file; before dealiasing |
| `box_class` | the paper's Table I regions |
| `table2_run` | the Table II label with the same box and Re_z |
| `file_disagrees_in` | a column of the file that differs by more than 1 % from the same ratio formed from its other columns |

In `paper_tables.csv`, `Sq2_over_eps` is the paper's S* (S q^2/eps); xi and zeta are its modified invariants
(6 zeta^2 = b_ij b_ji, 6 xi^3 = b_ij b_jk b_ki); B2 = (3 b_ij b_ij/2)^(1/2). run2 and run10 are Pumir, A. (1996), Phys.
Fluids 8, 3112, **as quoted in Table III**; that paper was not obtained.

## What the source does and does not give

- **No statistical error** per run. The paper states that production balances dissipation within 5 % in all cases (p. 6)
  and within 1 % for the two Table III runs, and gives the averaging times. No uncertainty on b_ij is stated.
- **No pressure-strain (slow or rapid) and no dissipation tensor**: not in the file, and not found in the paper's text.
  Only the scalar dissipation is given. (The database also has spectra and correlations; not looked at.)
- **The file and the paper are not the same record.** The runs that match a Table II box have shorter averaging times in the
  file (`ST_stat`) than in the table; Re_lambda, S*, xi and zeta still agree within 3 % (log). There is no run for L44.
- Which runs to use: the paper calls the boxes with 2 < A_xz (<~ 5) and A_xz < 2 A_yz "acceptable" (7 runs here); it
  says flat boxes (A_yz < 1) are constrained by the box, some on coarse grids.
- A few runs have file columns that disagree with each other (column `file_disagrees_in`); the velocity columns were used.

## Checks (`make_data.log`)

Trace b = 0 (by construction). P/eps = 2 |b12| S k/eps (an identity for ratios of means; with the file's own S* and P/eps
columns it holds within 1 % except in 3 runs). xi and zeta computed from the file's columns agree with Table II. Table III
satisfies P/eps = |b12| S* to its printed digits.

## Other sources

Schumacher & Eckhardt (arXiv:nlin/0005021) simulate a stationary shear flow between stress-free walls with body forcing:
not the same kind, not obtained. Pumir (1996): see above. No other public data set of this kind was found in one search.

## Who has seen the numbers

- The helper session that made this directory (2026-12-23): the whole database file, both paper tables, and parts of the
  paper's text, **including its statements comparing this flow with channels and the initial shearing of isotropic
  turbulence**. It compared nothing itself.
- The author of `b1d/v2_third_direction.md` (branch `claude/v2-third-direction`) read part of the paper's text, no data
  files; that page prints the paper's wall-normal intensity range, so the coordinator and one judge have seen it too.
  (Reported by the coordinator; the page was not opened here.)
- A second judge (`reports/turbmom_ops/judge/v2_third_direction.md`) quotes the range of S q^2/eps in Table II and the b12 it implies at P = eps, beside channel and pipe values; whoever read that report has seen this too.
