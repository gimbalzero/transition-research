# Examiner Milo: candidate 3, F3. STOPPED at step 1

**The page does not determine c² uniquely. Nothing computed: no script, Monte Carlo, convergence check, prediction, Ko or -S. No verdict.**

## What is fixed
- Waves k1+k2+k3=0; <u u*> = r P, r = E/(4 pi k²); sigma = sigma(t), the exact source of trio t.
- Norm: Gaussian Fisher metric, weight one. Components are divided by the Gaussian variance of each wave: |sigma|² = sum |sigma_abc|²/(r1 r2 r3); four waves likewise, with 1/(r r r r).
- Lambda† is the adjoint in that metric. So c² is not form_b's D, which applies the action twice (L_j(-m) L_i(m)). They agree for carrying, not in general with stretching. So the ruling's 2.6 limits do not check c².
- "Per trio": c²(t) = Re<sigma, Lambda†Lambda sigma> at t / |sigma|² at t, neighbours carrying their own source. The equal-trio statement forces this (see last section).

With a given independent stirrer (form_b's action), by hand:

c²(t) = [ int d³m r(m) sum_e sum_i sum_j <L_i sigma(t), L_j sigma(t_j)>' ] / [ |sigma(t)|²/(r1 r2 r3) ]

L_i: member i goes from k_i to k_i - m, L_ab = P_ac(k_i - m)[(e.k_i)delta_cb - e_c m_b] (up to a phase); t_j: i at k_i - m, j at k_j + m (t_i = t); e: two directions across m; < >': weight 1/(r r r) at the three image waves.

## Open: what is inside Lambda
The task says "stirring of the three by all other swirls" and points to form_b. The page says "W includes pairings where the stirrer is one of the three, all being one Gaussian field (ruling, finding 8)". Finding 8 says form_b's operator lacks exactly these.

For the image set (k1-m, k2, k3, m):

- **A. Given stirrer (task's pointer).** Only merges containing m: {m, member i}, i=1..3; the stirrer acts on the member. Formula above.
- **B. A plus the page's sentence.** Also the merges {k2,k3}, {k1-m,k3}, {k1-m,k2}, where the wave called stirrer is one of the correlated three. No back-reaction on the stirrer.
- **C. Exact Liouville, one Gaussian field.** All six merges, each with both legs acted on (includes reaction on the stirrer, also named absent in finding 8). This is what the page's own derivation (mean-square Liouville residual, fourth-order part) would give.

The page's sentence excludes A as written, but the task's wording and pointer give A. The sentence does not say whether it means B or C. I know of no identity making the extra terms vanish (not checked numerically), so these are expected to give different numbers. Choosing after seeing Ko would be a fit.

The coordinator would need to fix A, B or C in writing before any number.

## A second point, settled but worth recording
"‖Lambda sigma‖²" is a sum over all four-wave sets, each shared by several trios, so it needs a rule for dividing it.
- Giving each trio a share of the square is never negative, but stays nonzero where sigma(t)=0 (neighbours still contribute). c² is then infinite at the equal trio, against the page and the ruling.
- The quotient <sigma, W sigma> at t is finite there, but is **not** a square: non-negativity is not guaranteed.

So the page's "loss never negative" does not follow by construction for F3. A negative c² would leave tau undefined.

## Not done / not checked
Steps 2 to 5, including convergence at large and small stirrers. Whether that answer differs between A, B, C is unknown. Nothing sealed opened; repository unchanged.
