JUDGE REPORT  mode=AUDIT  item=push/smallest-flow  commit=d676a52d  (Merewenna)

**VERDICT: UPHELD WITH LIMITS.** The formula for the chances of X is right, and box B confirms it. Claim 1 stands. Claims 2 and 3 stand with added words. Claims 4 and 5 don't stand as worded, and the offered explanation of box A is contradicted by my runs.

| Claim | Ruling |
|---|---|
| 1 | Upheld. Exact for steady averages in any box (equations 1 and 9 have the same swirl term to 1e-14). It doesn't fix `<m>`. |
| 2 | Upheld with limits: "wander evenly" isn't enough (finding 3). |
| 3 | Upheld. Say that it is one test, not two (finding 5), and give the rest of the box A miss (finding 6). |
| 4 | Not as worded (finding 1). |
| 5 | First half upheld; the reason given is wrong (finding 2). |

## Derivation, done again
- **Exact, checked:** swirls never touch d and d never touches the swirls. The volume is kept and X is kept. V_1(1 - `<a1>`) = -V_9 `<a9>`. F = 1.8 V_1/sqrt2 = 3.1405 at d = sqrt2/10. L = 52.50 (B), 38.33 (A).
- **Other conserved quantities:** none among polynomials up to degree 4 except X and X^2 (six boxes, numerical rank). Others aren't excluded.
- **d:** it obeys d' = nu V_1(1/sqrt2 - 5d + 4m), so its mean is sqrt2/10 + 0.8`<m>`. Freezing it is right only as `<m>` goes to 0. The page doesn't say so.
- **Step 5:** the push spreads X at the rate D = (nu F)^2 tau X^(1/2)/16. The volume of states goes as X^3, and viscosity drains X at nu L X/4. No net flow of chances gives exactly the claimed p(X), X0, 0.96020 and 1.1696. The push is small, about Re^(-1/3) per turnover.

## Findings
1. **[decides, claim 4] "Set by how long the mean flow remembers" is too much, and "only do the mixing" contradicts it.** The strength is (nu F^2 tau/L)^(2/3): push and losses count as much as tau, and the mixing by rolls, streaks and waves is what fixes tau. In box A the formula misses. *In its favour (my runs):* four more boxes at Re 1e7, tau .37 to .63, give `<m>`Re^(2/3) = 2.68, 3.09, 3.09, 3.30 against 2.77, 3.16, 3.2, 3.5 by the formula. One tau for all would make it fall by 12% from first to last; it rises by 23%. So tau does matter, beyond box B.
2. **[decides, claim 5] The tenth doesn't come from missing small swirls.** It comes from d, the part of the mean flow that swirls can't touch, and from V_9 = 9 V_1. Take a9 out: there are now eight parts, still no handing on of energy, and `<a1>` goes to 0, not 0.1 (my run: 3.2e-4 at Re 1e6). What equal sharing does cause is that the swirls die away as Re^(-2/3).
3. **[limits, claim 2] Two assumptions are hidden in "wander evenly".** (a) The wandering must cover all states *fast against viscosity*. (b) The memory must have a finite integral. claim.md names speed only in a bracket. (b) is open in box A.
4. **[limits] The check offered for step 3 may be empty.** "Mean squares equal within 1 to 2% after 60 turnovers" has no log. The committed `tau.c` starts evenly over the sphere, and then the averages stay equal whether or not the flow mixes. A real check is run by run: over 8192 turnovers the mean a3^2 of single runs still scatters by 27% in box B and 79% in box A.
5. **[limits, claim 3] `<m>` and `<X>` are one test, not two.** Given near-equal parts, the exact energy balance gives `<m>` = L`<X>`/F. What is tested apart is one strength, the spread and the equality of the parts. `<a1>` near 0.1 tests only that `<m>` is small.
6. **[limits] Box A's miss is told too mildly in claim 3.** `<m>` is 6.2% and 5.2% below the *near end* of the range (1e6, 1e7), `<X>` 6.5% and 5.2%, about 11% below its middle. The spread is 11% too large, the parts up to 17% unequal.
7. **[decides, that paragraph] Box A's explanation isn't supported.**
   - *Viscosity cutting the memory* would let the strength climb into the range as Re grows. My runs: 4.21 to 4.24 at 1e7, 4.24(3) at 1e8, 4.28(5) at 1e9, spread still 1.30. The undamped memory by then calls for 5 or more.
   - *The regular state:* of 16384 undamped runs none stayed near one (greatest time-mean of m .33; the regular state has .99).
   - *Rival that fits better:* flow gets stuck where the roll holds most of the energy. 5.5% of the undamped runs in box A keep a3^2 above 2.5 X over 8192 turnovers, with almost no memory of m. In the driven flow at 1e7, X falls to .35 of its mean while the roll holds over half the energy (box B: .94). That is the "fast against viscosity" assumption failing. Consistent, not proven.
8. **[limits] "`<a1>` goes to 0.1 in both boxes" needs an exception.** The regular state of box A keeps .225 at 1e4 and 1e5. By that, the limit depends on the start.
9. **[minor] One sentence of step 5 is wrong.** The push doesn't feed energy at (nu F)^2 X^(1/2) tau; that is the *spread* rate of the energy. The feed rate is (7/8)(nu F)^2 tau X^(-1/2). Taken literally, the sentence doesn't lead to X0. The formula is right.
10. **[minor] The misses don't all shrink as Re^(-2/3).** The spread's goes .312, .134, .046, .015: a factor 2.3 to 3 a decade, not 4.6.
11. **[limits] Records are missing.** No log for tau or its windows. The run's analysis reads a file by a scratch path, and the raw output isn't committed, so `tools/verify_logs.py` can't replay it. Still provisional under rules 7 and 9.
12. **[minor] Blindness rests on the runner's word** ("claim.md not seen"). task.md names the prediction file and the quantities, and hints at Re^(1/3), but gives no number. No change after the freeze: claim, task, predict and tau programs are identical at 29b234d0 and d676a52d.

## tau, and room used afterwards
- **Box B, own program:** .397 to .403 for windows 64 to 512, .408(5) at 8192; at half the step .397(2) at 512. Confirmed.
- **Box A:** .786, .860, .920, .973, 1.016 for windows 32 to 512, then 1.055, 1.10, 1.15, 1.21(5) at 8192. It doesn't close. The method is right.
- The range .90 to 1.05 was pushed before the run and not touched after. Nothing forces its ends: .90 is the value at a window near 100. With no closed tau there was no prediction for Re to infinity in box A, only a guess.

## The line, box B
Re 1e6: `<m>` -0.5%, `<X>` -0.2%, spread +3.9%, worst part -4.0%. All are inside 5% and smaller than at 1e5: **agrees**, as written. The run's own error is 0.7%, so "within 1%" is earned.

| My program, box B | `<m>`Re^(2/3) | `<X>`Re^(2/3) | spread |
|---|---|---|---|
| 1e6 | 2.86(1) | .1716(5); half the step .1710(7) | 1.218 |
| 1e8 | 2.874(14) | .1719(8) | 1.173 |
| formula | 2.858 | .1710 | 1.170 |

## Free choices and what forces them
- Even weight over states: forced by volume keeping, *if* the flow mixes. F at d = sqrt2/10 and L: forced by the equations. Order of limits (mixing before viscosity): **not forced, open gap.**
- The flow, its nine parts, the boxes, box B as the judged one, Re 1e6, 5% and 10%: nothing forces them. All are owned up to except the choice of box B: its tau was known to close and box A's wasn't. The pages should say that.
- tau window: harmless in box B, decisive in box A. Dropping half of each run: the runner's, harmless. Leaving out two regular runs in box A: declared, harmless at 1e6 and 1e7.

## What may be said
- "Swirls push both parts of the mean flow equally, so `<a1>` = 0.1 + 0.9 sqrt2 `<m>` exactly in the steady state."
- "If the eight parts wander evenly over states of equal energy, fast against viscosity, and the memory of m has a finite integral, step 5 follows at Re to infinity with nothing fitted."
- "In box B a prediction made before the run gave the strength within 1% and its spread within 4% at Re 1e6. In box A it missed: 5 to 6% below the range, spread 11% too large, parts unequal."
- "Where the parts mix fast, the strength follows from push, losses and the memory of the mean flow."
- "This flow isn't enough: its swirls die away at high speed. The tenth that is left is the part of the mean flow they can't touch."

**For the owner:** "In a toy flow of nine parts we worked out by hand how strong the turbulence would be, before running it, and in one of two boxes we were right to 1%. In the other we missed, because the parts don't mix fast enough or evenly enough there, and we don't yet know exactly why. The toy lacks what real turbulence does, so this says nothing yet about real walls."

## What may not be said
"In this nine-part flow the strength is set by the memory" without naming box B; "only do the mixing"; "because nine parts can't hand energy on" as the reason for the tenth; the regular state as the likely cause in box A; anything about real walls, Re of a few hundred, or our equation.

## Not checked
The two committed box A regular runs; the runner's exponents and raw output; other conserved quantities beyond degree 4; the papers and novelty; push times beyond commit dates. The formula has no closure model to be set beside, and the pages show no baseline. My programs are in this folder (`t.c` tau, `r.c` runs, `w.c` roll share, `alg.py`).
