# Spreading rates of the self-similar free shear layers (B1D family F7)

`sources.csv`: one line per measured or DNS spreading value, with where it was read, whether the proposed row admits it
and why not. Used by `tools/b1d_rows_f7_f5t.py`; definitions and rules in `reports/turbmom_ops/b1d/rows_f7_f5t.md`.

| kind | meaning of `x` | conversion to S |
|---|---|---|
| `S` | the spreading rate in the row's own definition | none |
| `S_W`, `S_WM` | empty: computed from the other data directory named in `where` | Delta0/(2 W0); (U/U0) d(b/2)/dx |
| `sigma0` | Goertler parameter, U2 = 0 | 0.5 x 1.8124 / sigma |
| `sigma` | Goertler parameter, U2/U1 = r | (1+r)/(2(1-r)) x 1.8124 / sigma |
| `delta_fit` | d delta/dx, delta = x/sigma of the source's error-function fit | (1+r)/(2(1-r)) x (w/delta of its profile) x d delta/dx |
| `theta_fit` | empty: d theta/dx of AGARD SHL03 c16 | (1+r)/(2(1-r)) x (w/theta of its profile c29) x d theta/dx |

w is the distance between U* = 0.1 and 0.9. 1.8124 = w sigma/x for U* = (1 + erf(sigma y/x))/2.

`admitted` = 0 only for: forced flow, a second instrument set its authors reject, or Re_x below 4e5 (compiled
mixing-layer data). No value is excluded for its size.

Sources read on 2026-12-21: Birch & Eggers (1973), NASA SP-321 paper, NTRS 19730019424, tables 1-2 (read from page
images); Stanley, Sarkar & Mellado (2002) table 2; Hussein, Capp & George (1994) text (owner's copy); the other
committed data directories named in the file. The originals behind the compilations were not read.
