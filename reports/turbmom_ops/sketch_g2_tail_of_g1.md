# Sketch: is G2 the decaying tail of G1? (APG, Principle)

**SCREEN-GRADE, sketch lane, not evidence.** Data only; no solver run; no existing file changed. Written 2026-12-18 on
main 8d5b534. Groups G1 and G2 as in `principle_failure_map.md`.

## The test, fixed before looking

Question: are G2 (the Principle's near-edge C_f under-predictions at the first mild-APG stations: b1n:1500/1800/2100,
b2n:1500, m13n:1500) and G1 (the −15 to −19% C_f deficit at x = 600) one cause, G2 being its decaying tail?

- TAIL predicts: within each case |e| falls with x as β relaxes, and e collapses onto one curve of β (or of a
  history-weighted β) across cases, with G1 and G2 points on the same curve.
- NOT TAIL predicts: G2 errors do not track β or its history, or have a different sign pattern or station dependence.

## Data sources

- Principle error e (% C_f, F8 on): `validation/turbmom_r115_rescore.json`, `cells["Principle|apg:<case>:<x>"].on.Vf`.
- Status: `validation/turbmom_r116_rescore.json`, `cells[...].status` (DECIDED IN/OUT, UNDECIDED); otherwise
  `r115_pass` from R115.
- β(x), δ99(x), Re_θ(x): LES of Bobke et al. (2017), `data/apg_bl_dns/bobke2017_<case>.npz` keys `x, beta, delta99, Reth`.
- D69 starts: `validation/turbmom_d69_x600.log` (error at x0+75 and LES β at x0).
- ZPG comparison: `validation/turbmom_r106_verdict.json`, `cells["Principle"]["zpg:<Reθ>"].Vf`.

History measures, computed from the inflow x = 347 to the station: β̄ (plain mean in x) and β_h10 (upstream mean with
weight exp(−(x−x')/(10 δ99(x)))). The decay length 10 δ99 is chosen, not derived; 5 δ99 and 20 δ99 give the same picture
(r for all 25 cells: 0.53, 0.58, 0.60). dβ/dx is the local slope times δ99. "Edge" is |e| − 5 (positive = outside ±5).

## Table (25 APG cells)

| case | x | β | β̄ | β_h10 | δ99 dβ/dx | e (%) | edge (pt) | status | group |
|---|---|---|---|---|---|---|---|---|---|
| b1n | 600 | 1.06 | 0.78 | 0.85 | +0.017 | −15.09 | +10.09 | FAIL | G1 |
| b1n | 1500 | 0.96 | 0.99 | 1.01 | +0.009 | −6.13 | +1.13 | DECIDED OUT | G2 |
| b1n | 1800 | 0.92 | 0.98 | 0.98 | −0.011 | −4.58 | −0.42 | UNDECIDED | G2 |
| b1n | 2100 | 0.85 | 0.96 | 0.94 | −0.028 | −3.97 | −1.03 | UNDECIDED | G2 |
| b1n | 2300 | 0.66 | 0.94 | 0.90 | −0.136 | −3.35 | −1.65 | DECIDED IN | – |
| b2n | 600 | 1.58 | 1.03 | 1.14 | +0.060 | −17.61 | +12.61 | FAIL | G1 |
| b2n | 1500 | 2.07 | 1.84 | 2.01 | +0.056 | −4.15 | −0.85 | UNDECIDED | G2 |
| b2n | 1800 | 2.00 | 1.88 | 2.01 | −0.029 | −3.08 | −1.92 | pass | – |
| b2n | 2100 | 1.74 | 1.88 | 1.96 | −0.134 | −3.07 | −1.93 | pass | – |
| b2n | 2300 | 1.08 | 1.84 | 1.84 | −0.455 | −2.16 | −2.84 | pass | – |
| m13n | 600 | 1.62 | 1.25 | 1.35 | −0.000 | −16.89 | +11.89 | FAIL | G1 |
| m13n | 1500 | 1.09 | 1.32 | 1.26 | −0.006 | −5.22 | +0.22 | UNDECIDED | G2 |
| m13n | 1800 | 1.01 | 1.26 | 1.18 | −0.031 | −4.96 | −0.04 | DECIDED IN | – |
| m13n | 2100 | 0.92 | 1.21 | 1.10 | −0.039 | −4.32 | −0.68 | DECIDED IN | – |
| m13n | 2300 | 0.76 | 1.18 | 1.05 | −0.143 | −5.05 | +0.05 | DECIDED IN | – |
| m16n | 600 | 2.26 | 1.47 | 1.62 | +0.094 | −19.04 | +14.04 | FAIL | G1 |
| m16n | 1500 | 2.36 | 2.36 | 2.48 | −0.003 | −2.11 | −2.89 | pass | – |
| m16n | 1800 | 2.10 | 2.33 | 2.37 | −0.050 | −2.10 | −2.90 | pass | – |
| m16n | 2100 | 1.71 | 2.27 | 2.23 | −0.244 | −2.44 | −2.56 | pass | – |
| m16n | 2300 | 0.96 | 2.18 | 2.05 | −0.570 | −3.60 | −1.40 | DECIDED IN | – |
| m18n | 600 | 2.28 | 1.35 | 1.52 | +0.210 | −18.80 | +13.80 | FAIL | G1 |
| m18n | 1500 | 4.26 | 3.41 | 3.87 | −0.103 | +2.38 | −2.62 | pass | – |
| m18n | 1800 | 3.55 | 3.53 | 3.85 | −0.318 | +3.38 | −1.62 | DECIDED IN | – |
| m18n | 2100 | 2.56 | 3.46 | 3.61 | −0.530 | +3.58 | −1.42 | DECIDED IN | – |
| m18n | 2300 | 0.93 | 3.30 | 3.23 | −1.100 | −3.22 | −1.78 | DECIDED IN | – |

## Collapse statistics

| measure | r, all 25 | rms residual of a line, all 25 (pt) | r, x ≥ 1500 (20) | G1-only line applied to x ≥ 1500: mean residual (pt) |
|---|---|---|---|---|
| β | 0.22 | 6.25 | +0.83 | +14.4 |
| β̄ | 0.62 | 5.02 | +0.85 | +18.9 |
| β_h10 | 0.58 | 5.23 | +0.87 | +18.1 |

- Inside G1 the slope is negative: e = −12.2 − 3.0 β (r = −0.97). A larger β gives a larger deficit, as D69 found.
- At x ≥ 1500 the slope has the **opposite sign**: e = −6.5 + 2.3 β (r = +0.83, residual 1.5 pt). A larger β gives a
  smaller deficit, and at m18n (β 2.6–4.3) the error becomes positive. G2 sits at the **lowest** β of the
  downstream set (0.9–1.1, plus b2n:1500 at 2.07), and the highest-β downstream cells pass.
- Within a case, |e| falls 3–9 times from x = 600 to x = 1500 whether β falls a little (b1n 1.06 → 0.96, m13n
  1.62 → 1.09) or rises (b2n 1.58 → 2.07, m16n 2.26 → 2.36, m18n 2.28 → 4.26). The fall is set by x, not by β relaxing.
- No line in β or β-history puts G1 and G2 on one curve. A line fitted to G1 misses the downstream cells by 14–19 pt.
- D69 timescale: the G1 deficit appears within 75 units (about 4 δ99) of any start and follows the local β. A cause
  that adapts this fast leaves no tail 900 units (15–20 δ99) downstream, at near-constant β (b1n).

## Verdict: NOT TAIL (under the test as fixed)

G1 and G2 share only the sign (under). Their dependence on β is opposite. Within a case, the error falls at constant or
rising β. Neither local nor history-weighted β collapses them. Mean pressure-gradient history therefore does not link them.

Not tested here, and left open: a link through a non-β variable such as distance from the inflow, development length
or Re_θ. One fact points that way. The Principle's ZPG error at the same Re_θ (R106, interpolated) is −2.4 (b1n:1500,
Re_θ 2423), −1.8 (b1n:1800), −1.3 (b1n:2100), −1.7 (b2n:1500) and −2.0 (m13n:1500). That is about a third to a half of
each G2 error, with a residual of −2.5 to −3.8 pt that grows **as β falls**. This is the G4 low-Re drift plus a
low-β APG deficit. It is not a decaying G1. The read is screen-grade, and the ZPG and APG Re_θ definitions are not
reconciled here.

## What it means for a fix

- A fix aimed at G1 (a fast near-wall response to the local or recent pressure gradient, D72-type) should not be
  expected to clear G2. If it scales with β, it would push the high-β downstream cells (m18n, already +2 to +4) further
  over. Any G1 candidate must show that the x ≥ 1500 cells, m18n above all, do not move.
- G2 looks like two pieces. The first is the ZPG low-Re_θ deficit (G4), which k-ω 2006 passes. The second is a residual
  of about −3 pt at β ≈ 1 that shrinks as β grows; it is consistent with D65's inner/middle-length shortfall being
  partly cancelled at high β by the outer-length excess. A candidate for G2 should be checked against G4 at the same
  Re_θ first.
- To turn this into evidence, a claim-lane test needs: (a) a frozen prediction of the e-vs-β slope sign at x ≥ 1500,
  and (b) the G2 residual after the G4 drift is subtracted, with matched Re_θ definitions.
