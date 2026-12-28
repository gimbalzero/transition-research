# Does the pairs' miss fade with many weak trios? Plan (Alberada, DESIGN, read at 3b1d3156)
Lines and words: `lines.md`. Hash both first. "Pairs" = pair closure on its own two-time average, at fixed places.

## 0. Settled without a run
- **No gradient, like sizes, energy handed over:** pairs given the true energies stay 2 to 5% too strong with up to 342 partner trios; with random signs under 1% is left (`judge/push_endless_partners_audit.md`). There "it fades" is false.
- **Uniform random ride:** the exact exchange doesn't change; the pairs get a term without N. That miss can't fade.
- **Open:** gradient, stress, trio by trio, unstirred.

## 1. Waves
Free-slip planes, y in 0..pi, U = y - pi/2 (S = 1), given; no horizontal mean waves. Three components: plane waves can't live unstirred. Waves k = (i/mx, j/mz), 1 <= |k| <= 2. Three swirls each: flat cos(0), flat cos(y), lifting sin(y). `build.py` gives L_k = -(carrying + lift) - nu K², couplings by quadrature, u_-k = u_k*. Kept: energy trio by trio, z -> -z, (x,y) -> -(x,y).

**One flow in wider boxes:** nu, S and stirring per area fixed; per swirl q/(mx mz). Nothing is rescaled.

| mx² = mz² | 4 | 10 | 20 | 40 |
|---|---|---|---|---|
| waves | 20 | 50 | 94 | 192 |
| wave pairs per wave | 6.5 | 14 | 24.7 | 51.4 |
| N_eff | 6 | 12 | 24 | 49 |

Strength, from exact averages, n = push by swirls, shell waves only: **Om² = sum<|n|²> / sum<|u|²>**. N_eff = (sum w)²/sum w², w = a wave pair's part of <|n_k|²> for strangers; mean over waves.

**Scrambled twin (X):** one random sign per whole wave trio, on all its couplings (`sgn=seed`). L, energy rule and pair equations are the same; only rings of trios feel it. Pairs become exact for X as N grows (Kraichnan's random coupling). So X checks the pair program, and T against X shows rings without a closure.

| cell | nu | q | sizes | twins |
|---|---|---|---|---|
| S stirred | .02 | .004 | all | 3 |
| U unstirred | .02 | 0 | all | 3 |
| G no gradient (S=0) | .03 | .02, only \|k\|² <= 2.5 | 4, 40 | 1 |
| S+ undo | .015 | .004 | 40 | 1 |
| A aspect | as S | | (mx²,mz²) = (20,5) | 1 |
| R0, R1 slow | as S | | (4,16), (36,16) | 0 |

R adds the streak (0,1/4), flat cos(0) only, both ways coupled, own loss .05 (made up, replaces viscosity), stirring .1·V²/2; V² = 0 or 16.

## 2. Exact side
`ex.c`: RK4 between half steps of noise, 16 flows. **Add:** X_abc = <u_k1,a u_k2,b u_k3,c> for each wave trio k1+k2+k3 = 0, every .5 units; Om without the streak. h = .02 (.01 for R, S+). Time per flow: 40000, 15000, 5000, 2000 for the four sizes, half for twins; burn 100 (R 200). Two seeds = halves a, b; 8 batches each. Start each part from a saved state.

## 3. Pairs
C_k(a) = <u_k(t+a) u_k^H(t)>, G_k(a) the answer. A = coupling, symmetric, summed over *ordered* pairs p+q = k (`build.py` stores 2A for p != q):

    dG_k/da = L_k G_k + int_0^a Sig_k(a-s) G_k(s) ds,  G_k(0) = 1
    Sig_k,ij(a) = 4 sum_p A^k_i,bc(p,q) G_p,bb'(a) C_q,cc'(a) A^p_b',c'j(-q,k)
    D_k,ij(a)   = 2 sum_p A^k_i,bc C_p,bb'(a) C_q,cc'(a) A^k_j,b'c'*
    g = (-iw - L - Sig^)^-1,   C^ = g (Q_k + D^ + D^H) g^H,   ^ = int_0^inf e^(iwa) da
    X_abc = 2 int_0^inf da [ G_k1,aa' A^k1_a',b'c'(-k2,-k3) C_k2,bb' C_k3,cc' + two cyclic ]

- **(i) Given R (decides):** put in the exact R of one half. Each turn choose the Hermitian Q_k (9 numbers, linear) that makes C_k(0) = R_k. Q_k is an output.
- **(ii) Loop closed:** Q_k = the flow's stirring, R comes out. U: stirring .0002, .00005, then 0.

Subtract the uncoupled G, C before transforms (as `pairs.py`). Age step .05, products to age 12.8, transform length 4096; repeat with step .025 and with twice the ages.
**Uniform ride,** closure only: Sig_k += -(V k_x)² G_k(a), D_k += (V k_x)² C_k(a), V rms(k_x) = Om, rms weighted by energy. Exact answer: the draws without ride.

## 4. Readings
Per wave trio t: H_t,k1 = 4 Re sum A^k1_a,bc(-k2,-k3) X_abc* on each leg (half if k2 = k3); three legs sum to zero. P_t = the same exchange's rate of change of <uv> (put W^t into 2 Re sum uv_ab(W_ab + W_ba*)).
With J exact, M pairs, halves a, b:

    d² = sum_t (J^a - M^a)·(J^b - M^b) / sum_t J^a·J^b       de: J = H,  ds: J = P
    beta = sum J^a·M^b / sum M^a·M^b
    ring² = d²(T) - mean d²(X)
    r = <uv>_pairs/<uv>_exact - 1 (loop closed);   Dx = <uv>_X/<uv>_T - 1 (no closure)

**Noise drops out of d² on average,** as the halves are independent; a negative d² is kept. So a miss below the error bars is read from d², never from |J - M| of one run. Weights: trios count by what they exchange. Errors s: jackknife over batches, plus scatter over twins. Fit y = y_inf + b/N_eff for d², r, Dx; report, but let the lines read the sizes.
Not measured: the sea's whole answer (dear); Dx shows its ring part.

## 5. What each explanation predicts (size 40 against 4)
| | de T | de X | ring | r T | Dx |
|---|---|---|---|---|---|
| fades | x .35 | x .35 | 0 | to 0 | to 0 |
| settles (geometry) | flat | x .35 | flat, > .05 | flat | flat |
| energies only | ds and r stay, beta to 1 | falls | in ds | flat | flat |
| scaling | falls with Om; back in S+ | same | – | – | – |
| gradient matters | G unlike S | falls | differs | – | – |
| grows | up | falls or up | up | up | up |
| pair program wrong | – | **stays** | – | – | – |
| lattice, mirror trios | A unlike S | – | differs | – | – |

x .35 = (49/6)^-1/2, for errors random from trio to trio.

## 6. Controls, in this order
1. Energy leak per trio < 1e-12; trio counts against a brute-force list; ordered/doubled A.
2. `S6`, `U1` of `real-waves` are this set at mx² = 1 (6 waves). Draws: stress within 3 s of -.3607 and -1.121. Pairs loop closed, S6: +2.2 ± .5% (judge). Also equal to `pairs.py` there within .2%.
3. Known answer, no draws: couplings x .01, size 4: pairs' X equals the linear trio solve (L on three legs) X = -(2 A R R on each leg) within .1%.
4. X falls (line 2).
5. **Must fail:** uniform ride (line 6).
6. Half step for draws (S 10, U 10); age step, ages.

## 7. Programs
- `build.py`, `ex.c`, `pilot.py` (my folder): fit to 192 waves; need X_abc and saved states.
- `real-waves`: `draw.c`, `core.py` right but unfit above some 10 waves (all N² averages; loops N³; full trio matrices). `pairs.py` right in stirred cells, reference only. `upairs*.py` unfit: no valid answer at zero stirring (judged).
- `trio-in-sea`: `lib`, `six` tiny nets only; `lift*`, `threads` test other forms. Not needed.
- Write the pairs' sums in C.

## 8. Cost (pilot, one thread, 16 flows)
Steps/s: 15000, 3600, 1200, 300 for the four sizes; 5500 for (4,16). Correlation time .7 to 1.4. Error of the stress about .2% at the times above. Draws: about 2.5 core hours, no part over 6 minutes (split longer ones by state). Pairs, counted, **not timed**: 5 s a turn at size 40, 60 turns: 5 minutes; about 2.5 core hours. Together about 5 of the 12 allowed. If a turn takes over 10 s, drop A, then the third twin; never a size of S or U. Order: S, U, uniform ride, G, S+, R, A.
