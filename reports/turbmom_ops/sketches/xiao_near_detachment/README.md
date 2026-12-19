# Xiao near-detachment rerun of the separated-growth-rate screens (screen-grade)

Sketch-lane numbers: never evidence, never on the scoreboard. Coordinator request, owner-approved 2026-12-19.

- `PREDICTIONS.txt`: copy of the inventor screens' frozen bars (addenda 1-12, unchanged), plus addendum 13 (written
  and committed in 71a7d82 before either script existed) and addendum 14 (results).
- Data: `data/periodic_hills_parameterized_xiao2020/derived_near.npz` (`make_derived.py --near`).
- `screen10x.py` / `.log`: addendum 9 screen (state at the last station upstream of x_s) with the 21 Xiao main bubbles.
- `screen11x.py` / `.log`: addendum 11 screen (quantities over 0 ≤ xi/L_b ≤ 0.1) with Xiao.
- Each script reruns the committed original from
  `reports/turbmom_ops/ideas/inventor/2026-12-19_separated_growth_rate_screens/` and checks it reproduces its log.

Run: `OMP_NUM_THREADS=1 python -I <script> <repo root>`.

Outcome: addendum 9 SET EARLY IN THE LAYER at n 33 (rho_up +0.32, tau*_up +0.29); addendum 11 Q1, Q2, Q4 and Q5 all
KILLED at n 25/25/29/29. Details and limits: addendum 14.
