JUDGE REPORT  mode=DERIVATION  item=V2 length equation  commit=df7028d
VERDICT: SOUND WITH LIMITS for sections 11 and 12. Section 10 stays UNSOUND until corrected.
The 1/l algebra is right and its layers are approached. Its fifth "test" only restates decay exponent n > 1, and over the outer 1–10% of a gap it is no closer to a square root than S-A.

FINDINGS
1. **limits: last ruling's corrections are mostly not in.**
   - Lines 144 and 186–190 still give S-A's decay row, "source positive for every shear" and d^1. Line 8 also counts S-A among the decay failures.
   - The numerical layer is not committed, and stability is listed as unchecked.
   - Only the k·l "yes" is withdrawn.

2. **decides: 36 of 36 rederived, but the test is thin.**
   - Given the other four flows, 1/l's layer needs exactly 2n² > 1 + n, so n > 1, whatever the other two numbers.
   - The scan starts at n = 1.05. At n = 1, the measured value the page itself quotes, I get 0 of 9.
   - The square-root layer is the only flow not fitted, so this is a consistency check, not a prediction.

3. **Open range: a wide family, not a point.**

| q | p passing 36/36 |
|---|---|
| −0.5 | −0.66 to −0.25 |
| −1 | −0.83 to +0.01 |
| −2 | −1.16 to +0.27 |

   1/l sits on the edge, and nothing here selects it. ω, ε and 1/(k·l) fail as stated.

4. **Signs.**
   - Both diffusion numbers and c2 are positive.
   - c1 runs from −0.10 to +0.21, so "positive constants" isn't guaranteed.

5. **Approached: yes** (linearised, all 36 sets).
   - Square-root and log layers: two growing and two decaying exponents.
   - Shear-free layer: two growing, plus amplitude and origin shift. This is also the right count.
   - The slowest square-root exponent is only 0.05 to about 0.55, so approach can take many decades.

6. **Full gap solved without viscosity.** Log-law values were set at the driven wall and arbitrary ones at y/H = 3·10⁻⁵ (reference set m 1.2, P/ε 1.6, n 1.35). Doubling the grid changed the exponent by at most 0.001.

| y/H | 1/l exponent | 1/l dU/d√y | S-A exponent | S-A dU/d√y |
|---|---|---|---|---|
| 0.001 | 0.513 | 2.80 | 0.546 | 3.29 |
| 0.01 | 0.535 | 2.94 | 0.556 | 3.70 |
| 0.1 | 0.663 | 3.51 | 0.602 | 4.31 |
| 0.2 | 0.833 | 4.13 | 0.891 | 4.98 |

   - Changing the inner k threefold, or l twofold, moves the exponent at 0.01 by at most 0.007.
   - Four other sets give 0.528 to 0.558 at 0.01.
   - Additive constants and friction can't be had without near-wall terms, which the page doesn't define.

7. **k·l withdrawal: right.** c2 − c1 = (q/m)(ε/P − 1) < 0 for every q > 0 when P > ε. It holds for constant coefficients and gradient diffusion of ψ only.

8. **Section 11: algebra sound, constants matter.**
   - Memory is 1/C1: 0.67 at C1 = 1.5, 0.56 at 1.8, 0.33 at 3.
   - **limits:** "within 6%" assumes arrivals with home-made vv/k (0.52), which the page doesn't say. With arriving vv/k = 1, the eddy viscosity is 18–21% low (C1 1.8, C2 0.6), and up to 32% low for C1 1.5, C2 0.4. With C2 = 0.4 it is up to 9% low even on the page's assumption.
   - "No true square-root layer" as a fault in all standard models must exempt S-A in practice.

9. **Worth a build as version 2's length equation? Not on this evidence.**
   - *Could change:* k-ω's wrong near-wall exponent, and shear-free decay (by calibration).
   - *Could not change:* stress memory, the zero-stress/zero-shear offset, rolls, rotation, roughness.
   - S-A is already near-square-root and, as you told me, misses the rows. So this form alone is unlikely to be the missing piece. Slope and additive constant do differ, so that isn't proof.

WHAT IT MAY CLAIM: a family of length equations with q < 0, including 1/l, fits four flows and admits an approached square-root layer if n > 1.

WHAT IT MAY NOT CLAIM: five independent passes; that 1/l is singled out; any gain over S-A in the rows; novelty.

NOT CHECKED: turbulent edges, viscous wall terms, channel core and time stability for 1/l; published-model constants against their sources (scripts replayed only); Knopp, Kantha, Rao & Hassan and Catris & Aupoix texts; S-A values are from my last run.

My solvers were temporary and are deleted, so findings 3, 5 and 6 need a committed script before citation. My worktree is removed.
