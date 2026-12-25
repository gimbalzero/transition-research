JUDGE REPORT  mode=GATE (second)  item=ideas/v2_small_box_plan.md part 2  commit=1873154  (Augustin)
VERDICT: **NOT TESTABLE as written.** With A to E put in unchanged: FROZEN WITH LIMITS, no third gate.

FINDINGS
1. [decides] **The death mark can't see death.** With the exchange off from the start, average energy at S t 120 is 1.5e-3, above the limit 0.001; off from S t 40, 4.8e-2 after 100. Waves with k_x ≠ 0 are gone within 10.
2. [decides] **A wrong triad strength passes every check.** At second order the exchange adds nothing to -uv (I get 1e-17), and energy conservation holds for any factor. A factor λ changes settled -uv by 1/λ².
3. [decides] Below half living, whether "Stop" also falls is open.
4. [limits] The late step check is weak: chaotic runs, wide error.
5. [limits] By part 1, halved or doubled fading gives no stop; only a grossly wrong memory does.

CONDITIONS: 2, 4, 5, 6, 7, 9 met. 1 lacks scheme and step (D). 3 fails (A). 8 fails (B). 10 needs C and E.

WORDINGS
A. "Dead draw: energy in the waves with k_x ≠ 0, after put-back at S t = 120, below 0.001 of the average start energy. The share living at S t = 60 is printed too."
B. "If fewer than half the draws live on either net, this word replaces Pass and Stop. The ratio over living draws alone is printed with its interval; Stop also needs it outside 0.5 to 2, same side, both nets. Otherwise: between."
C. "Without shear and viscosity, the second time derivative at the start of each wave's average energy, computed per draw without stepping, equals the form's exchange of its exact source, within 3 standard errors; the overall factor between them is 1 within 2%."
D. "Fourth-order Runge-Kutta, step 0.02; averages at S t = 60, 62, ..., 120. Halving the step changes each of 32 draws at S t = 2 by less than 1e-4, relative. Start evenly over waves with |k| <= 2."
E. "Checks and timing print pass, fail or relative numbers only. Records and progress files are sealed, their hash committed, until the sealed run's first reading is committed or its plan formally closed."

PRINTING RULE: **enough, with E.** The sealed plan (P2) forbids "k and -uv together" and anything giving b; -uv alone gives neither.

NOT CHECKED: whether 256 draws suffice; computing time; part 1 replay.
