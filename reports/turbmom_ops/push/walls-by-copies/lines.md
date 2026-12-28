# Lines, written before any run (Adelind, 28 December 2026)

## Checks (made-up or committed model cases; no flow data)
| # | Check | Line |
|---|---|---|
| K1 | exchange sum over swirls, Re sum a^H N, for true and for random couplings (M = 1, 4); exchange mean <-> swirls | below 1e-12 of the sum of absolute terms |
| K2 | M = 1, true coupling, walls: against `src/turbmom/chdns.py` on the same Galerkin space and the same start | energies and mean agree to 1e-3 at t = 1, and the gap falls as the step is halved |
| K3 | size 4 case of `many-waves` (S, U), random signs: <uv> and E at M = 8 against the committed pairs (S -0.87744, 16.122; U -0.77750, 13.423) | within 3%, statistical 2s below 1.5%; M = 1 true coupling gives the committed exact draws (-0.800, -0.700) within 2% |
| K4 | Wulfhild's stirred Re_tau 10 solve (E 14.084206, int abs uv 0.314307), M = 1, 4, 16 | at M = 16 within 3% |

## The question
No stirring. Re_tau 40, 60, 90. Box 2 pi x pi (in h). Nets "5 x 5" (k_x index -2..2, k_z index -2..2) and then 7 x 7; motions a wave 8 + 8, checked at 12 + 12.
Three starts, mean laminar unless said, E = int over the gap of <u u> in u_tau^2 h:
A: random in all motions of all waves, E = 10. B: k_x = 0 wall-normal motions (rolls), a little noise elsewhere, E = 3. C: random, E = 30, with a
blunted made-up mean 0.3 (Re_tau/2)(1 - y^8).
- **dies:** E < 0.01 and still falling at the end of the watch; lifetime = first time E < 0.1.
- **lives:** E > 0.1 at all times up to the end of the watch: T = 300 h/u_tau, survivors at M = 4 taken on to 1000 if the time allows.
- **grows without bound:** E above 1e4 or not finite; only counts if it does so at half the step too.
- Per (Re_tau, net, M): "lives" or "dies" if all three starts agree, else "mixed". Reported for M = 1 random, 4, 8 (16 if cheap) and, beside
  them, the truncated true flow (M = 1, true coupling) as lives/dies only. Nothing is chosen by the outcome.

## Added 28 December 19:29 UTC, before the longer watch (after Wulfhild's finding that memory near rest reaches about 80 h/u_tau)
Survivors at M = 4 go on from their saved states to **T = 1000** h/u_tau (about twelve such memory times): 5x5 8+8, Re_tau 45 (A), 50, 60, 90 (A, B, C); 5x5 12+12,
Re_tau 60 (A, B) and 90 (A). Same words and thresholds; "lives" now means E > 0.1 at all times to 1000. All are reported.

## Added 28 December 19:51 UTC, after the 16+16 runs at 300, before the runs below
(1) Truncated true flow at 16+16, Re_tau 60 and 90, three starts, T = 300 (the control on the same net; lives / dies only). (2) 5x5 16+16, M = 4, Re_tau 90, the three living
runs on to T = 1000, because at Re_tau 60 deaths came as late as 290.
