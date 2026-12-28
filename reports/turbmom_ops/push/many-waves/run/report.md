# Does the pairs' miss fade with many weak trios? Run (Amalswind, 28 December 2026)
**JUDGED (Wiborada, [report](../../../judge/push_many_waves_audit.md), whose wordings bind): UPHELD WITH LIMITS; a second hand agrees at sizes 4 and 10. "Settles" means only "hasn't faded by 192 waves": r falls unevenly with size, and no limit for endless waves may be quoted. In the lab entry below, .087 and .089 are ring, not ring², "7%" is 7.5%, and small nets do exaggerate the miss. Still PROVISIONAL.**
Frozen: `plan.md`, `lines.md`; `addendum.md` holds over them. "Pairs" = pair closure on its own two-time average, at fixed places. Size = mx².

## By the lines
- **S: SETTLES**, with ENERGIES ONLY. **U: SETTLES**, with ENERGIES ONLY.
- **The claim: "dead as worded".** Condition 3 is met in both families: loop closed, |r(40)| = .053 (S) and .075 (U), over .03, and de(40) over half of de(4).
- **Loop closed:** r is "no decision" by "fades / stays" in both (over .03, not shown to stay).
- **Without a closure (part one, frozen line):** S "not met"; U "not decided with 2s".
- **Condition B:** "It hasn't faded by 192 waves." Larger of |beta - 1|, |r| at 40: S .053, U .075, so "yardstick here".
- **Not run:** lines 5 (S+), 8 (R), 9 (G), 10 (A): no word on them, nor on boxes other than square.

| | S 4 | S 10 | S 20 | S 40 | U 4 | U 10 | U 20 | U 40 |
|---|---|---|---|---|---|---|---|---|
| waves | 20 | 50 | 94 | 192 | 20 | 50 | 94 | 192 |
| de, flow (given R) | .133 | .107 | .087 | .095 | .131 | .101 | .097 | .098 |
| de, twins | .124 | .082 | .055 | .036 | .126 | .080 | .058 | .041 |
| ds, flow | .046 | .032 | .037 | .031 | .053 | .035 | .038 | .033 |
| ring (H) | .047 | .070 | .067 | .087 | .038 | .062 | .078 | .089 |
| beta (H) | .947 | .971 | .985 | .985 | .946 | .977 | .984 | .985 |
| beta (P) | 1.038 | 1.019 | 1.030 | 1.023 | 1.043 | 1.022 | 1.031 | 1.023 |
| r, loop closed, flow | +.083 | +.054 | +.071 | +.053 | +.116 | +.078 | +.101 | +.075 |
| r, same pairs, twins | +.047 | +.021 | +.014 | +.005 | +.069 | +.033 | +.024 | +.011 |
| Dx, stress | .034 | .032 | .057 | .048 | .045 | .044 | .076 | .063 |

2s: de up to .008 (twins .012); r to .006; Dx .03 at size 4, to .007 above. U's r is at stirring .00005 (at .0002: .123 and .083 at sizes 4 and 40; at 0: .114 and .072, which decides nothing). Ride, beta(ride)/beta: S 1.35, 1.34; U 1.36, 1.35 (sizes 4, 40). Loop closed, sizes 4, 40: de S .109, .076, U .135, .092; ring S .038, .068, U .074, .083. At 40 pairs are nearer the twin than the flow in r and de.

Condition 3, given R, flow: Q_k eigenvalues -.0073 to +.0097 at size 4 (true q .001, 0), ±.0008 at 40 (true .0001, 0); negative share of C's spectrum at most .24%.

## Controls (all hold)
1. Leak per trio under 4e-15; trio counts match brute force; couplings match a grid computation to 1e-14.
2. Draws: S6 -.3597, U1 -1.113. S6 pairs +2.50% (`pairs.py` +2.48%).
3. Couplings x 1e-4: X off .006% (x .0003: .049%).
- Judge's pair program: stress within .002% on size 4, .02% on S6 (theirs not quite settled).
- Draws: balance within .1%; time steps within 0.8 joint s; 2s of <uv> at most 1%; noise of ring² at 40: .00044 (S), .00030 (U).
- All given-R and loop-closed cells passed step and window checks without doubling. Given R, 13 cases with two accepted starts differ in H by under 4e-6.

## Changed, chosen or dropped
- Numerics: reference (1+a)e^{(L-1)a}, products to 25.6, transform 8192, g before the nudge under .5%. Rests on condition 1's "no window" clause, shown on S6 and size 4, not at 40.
- **Amendment 1** (before any miss was read): checks started only from C = G R, which often runs away. Loop closed, C = R e^{-2 Om a} answered in every cell; G R or 2R in only 5 solves (U, 10 and 20), within 3e-5 of it, none in S or at 40. So one answer isn't shown to be the only one.
- Solves still changing by over 1 after 150 turns were given up.
- One draw (U 20, twin 4) lengthened by a quarter to meet the 1% line.
- Pair twins: 3 at sizes 4, 10; 8 at 20, 40. Second start and checks on flow and twin 1 only.
- Times per seed. A, R, G, S+ dropped (condition 9). About 19 core-hours used of 12 allowed.
- Jackknife: M fixed per half, |d²(swapped M) - d²|/2 added.

## Not checked
No second coder of the exact side or the readings; logs are .txt, outside `verify_logs.py`. Raw draws (639 MB) and pair answers (2.1 GB) stay on this machine (`*.sha256.txt`).

## Lab book entry
### A test of many waves, run (Amalswind, 28 December 2026)
**Question.** Does what pairs get wrong fade as each wave belongs to more and weaker trios?
**Reasoning.** Flow and twin have the same pair equations and exchange (couplings enter squared). By 192 waves the twin's miss per trio falls from .12 to .04 while the flow's stays near .095, and ring² = d²(flow) - d²(twins) does not fall (.087, .089).
**Outcome.** S and U SETTLE with ENERGIES ONLY; claim "dead as worded". Loop closed the stress is 5% (S) and 7% (U) high at 192 waves. One gradient, one box shape, up to 192 waves.
**Label.** PROVISIONAL: words of frozen lines, not yet judged.
**What broke.** "Small nets exaggerate the pairs' miss, which fades with many weak trios", on this family.
**What it taught.** A miss per trio stayed that the twin does not have, while energies and each trio's mean stress transfer came close.
