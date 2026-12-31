# Weak shear, small swirls (Ingeborg, DESIGN, 68c4f4df, screen-grade)

f=4π/15, t_N=(εk²)^(-1/3), δ=S t_N. **Σ=C1 + C2=-6fA**, the stretching part alone.

## 1. Does the evidence bear "miss"?
**Yes for "the eighth form fails line C1". No for "its physics carries too little momentum".** Stirring, large swirls and chance aren't copied.
- "Every closure tried" is wrong: the classical one gives 0.42, several cards 0.45 to 0.76 (`cards_1.md`). The low ones share much of their build.
- C2 "holds" only through the widened band: 0.133 is half the larger run's 0.28, as C1 is of 0.48.
- **Found after the fact:** Σ moves little. Eighth: 0.380 (t=2), 0.378 (t=4), 0.443 settled. Kaneda 0.43. Simulations: 0.80, and 0.75±0.05.

## 2. Rivals
**Test**
| | Rival | Known |
|---|---|---|
| T1 | Stirring stopped with the shear | The letter doesn't say. The bench does |
| T2 | Large swirls differ (k < 4) | The authors call it sensitive to them |
| T3 | Chance: one field, 13 shells | My Gaussian estimate: 0.16 to 0.10 per shell, 0.035 for the mean. Their ±0.16 is scatter between shells, not the error of the mean |
| T4 | Not first order | δ=0.48 to 0.19. E12 is odd in S, so smooth corrections are δ²; the cap can add S·abs(S), relative size δ |
| T5 | ε in ξ taken at another time | Cube root: ε down 40% is 19% |

Copied: sizes, time, energy, R_lambda. The larger run's 0.48±0.06 comes without S or time; the eighth is below it too.

**Equation**
| Choice | C1 at first order |
|---|---|
| 1, 2, 6 | Can; sign unknown |
| 3, 4, 5 | Through the round memory: longer lowers both in the classical family. Strength of *lopsided* fading: 0.002 |
| 7 | Small: all lopsided stirring gives 0.002 (C2 -0.014) |
| 8 | Kaneda's version: C1 +0.09, C2 -0.06, Σ only +0.03 |
| 9 | A few percent at most (νk² against the rate) |
| 10 to 14 | None on a steady round state (but T4). **In decay the cap acts at order one** |

E1: return to round too strong. E2: source too weak through the joint correlation.

## 3. The computations
**D0, data only.** Figure 2 of the letter is vector graphics. Read N1=-E12/ξ and N2=-E12_ii/2ξ at k=1 to 16, four curves. Runs (S=0.5, St=1) and (S=1, St=2) are both at t=2, apparently from one initial field; at first order they coincide. Mean of Σ over k=4 to 16, with Σ(S):
- chance removed: 2Σ(1) - Σ(0.5), ±0.052
- S·abs(S) removed: 2Σ(0.5) - Σ(1), ±0.076
- S³ removed: [4Σ(0.5) - Σ(1)]/3, ±0.050

**P0, growth.** Eighth form as in `eighth.py`, Σ(k, t) at t=1, 2, 4, over D0's, against t/t_N.
**P1, stirring off.** F=0 for t > 0; r(k, t) from the round equation; dy/dt gains -y dln r/dt; ξ with ε(t). No cap; say so.
**P2, their large swirls.** For k < 4: A=-(N1 + N2)/(6f), B=A - N2/f from D0, y=(A, B) ε^(1/3) k^(-13/3)/r, linear in t between 0, 2, 4, linear in ln k; zero for k < 1. Free for k >= 4.

**Controls**
- Exchange off, k^(-5/3): C1=(2/9) Ko t/t_N, C2=(8/45) Ko t/t_N; summed over sizes d(-uv)/dt=(4/15) S K. Exact, within 1%.
- P1 with F kept, and P2 fed the rule's own large swirls, return 0.245 / 0.133 within 0.002.
- Two grids and two step sizes within 2%.

**Predictions** (P1, P2: shifts from the classical closure, errors by judgement)
| If the cause is | D0, Σ at t=2 | P0, simulation over rule | P1: C1 / C2 / Σ | P2 |
|---|---|---|---|---|
| T1 | 0.8±0.15 | grows with t | 0.31±0.04 / 0.09±0.03 / 0.40±0.03: **Σ stays low** | small |
| T2 | same | departs first at small k | same | C1 up, C2 down; Σ moves under 0.1 |
| T3 | first reading near 0.38 | random in k | same | small |
| T4 | readings differ, most at small k | grows with S | same | small |
| E1 | 0.8±0.15 | 1 at early t/t_N, then rises | same | small |
| E2 | same | above 1 as soon as t/t_N is about 1 | same | small |

P0 separates E1, E2 weakly (earliest t/t_N=1.05).

## 4. First: D0, to be frozen as it stands
Against the eighth form's known 0.380 at t=2:
- **All three readings above 0.38 by more than 3 of their own uncertainties:** T3 and T4 fail as explanations. "Too little stretching response at first order" may be said here. Then P2, P1, P0.
- **Any reading within 2 uncertainties of 0.38:** "miss" is withdrawn; this simulation can't decide.
- **Otherwise:** undecided.

Then: if P1 or P2 moves Σ by more than 0.15, the test as built is at fault. If neither, the cause is local: memory or return (choices 1 to 6).

## 5. Left open
Did they keep stirring? E1 against E2: a lopsided field released without shear. Choices 1, 2, 3: measured triple correlations over time.

## 6. Seen
The reports named; both papers' text, **not** figure 2. `near.py`, `near2.py`, classical closure only: C1/C2 0.291/0.117, 0.347/0.097, 0.422/0.046 at t=1, 2, 4; stirring off 0.496/0.005; large swirls zero 0.355/0.124, A only 0.560/-0.017, B only 0.236/0.185. Eighth and Kaneda's: not run.
