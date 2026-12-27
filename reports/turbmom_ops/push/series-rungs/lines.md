EXAMINER REPORT  mode=LINE  commit=321953906f8d991f6c52d86222fcdde61fa61691
# Lines for F3, "the whole series" (Edeltraud). Written before any rung was computed on any net.
Seen before: table.csv with the true hand-downs h, the rings report (rung-1 relatives are about 9% off, so rung 1 is not blind), and toy.log (below).

## 1. Recipe
Net: dx_a/dt = -n_a x_a + noise(2 n_a F_a) + c sum_t A^t_a x_b x_c, white noise, six real swirls. The sign symmetries make R, mu and Q diagonal: **one mu_a and one Q_a per swirl**.
One-time steady state, exact in the order: L_lam = L_0 + lam (...), L_0 = Gaussian with covariance E_a and rate w_a = n_a + mu_a. Hermite moments m_k at order k
come from orders below by division with e.w. For R at order K only degrees <= min(3j, K+2-j) at order j matter, so nothing is cut off. **Rung r = order 2r in lam** (odd orders of R hold no new
swirl-on-swirl; rung 2 is the first with four trios, a ring), so rungs 1 to 4 need polynomials of degree <= 4, 6, 8, 10 at the most.
*Reading of "- c f".* Noise strength is taken linear, (1-lam) Q. Taken literally, (1-lam)^2 Q, one temperature is not kept: with R = F, Q = 2 mu F, orders 1+2 of the linear part
give -mu^2 F/w^2, not 0. That literal version (**LIT**) is dead by this check; it is not run on the 40.

Two answers must stay unchanged, two conditions per swirl for mu_a, Q_a. Second condition:
- **G**: R(0) and the whole answer to a nudge, int G dt (the steady shift under a small constant force).  (the page's second form)
- **P**: R(0) and the whole two-time average, int R(t) dt: pair averages only.  (the page's first form: R at one time alone leaves mu free, so it is no recipe)

"Orders up to n leave them unchanged" has two readings, built differently:
- **O** (order by order): mu = sum_k mu_k, Q = sum_k Q_k with lam^k before mu_k, Q_k; every order 1..2r changes nothing; the sums must give back w_a - n_a and 2 w_a E_a - 2 n_a F_a.
- **S** (as the equation is printed): one mu, Q at order lam; only the sum of orders 1..2r changes nothing.

Four forms: OG, OP, SG, SP. Answer of a rung: the E it chose itself; h = sum over the four weakly fed swirls of n(E-F), D = ln(h of twin +/h of twin -). Solution: the branch
followed from c = 0 (continuation, Newton). If the branch ends, or E or w <= 0, before the net's c: **no answer** at that rung, a miss on every count.

**Rung 1 by algebra.** O: order 2 gives  n_a(E_a-F_a) = c^2 sum_t A_a th_t B_t, B_t = A_a E_b E_c + A_b E_a E_c + A_c E_a E_b, th = 1/(w_a+w_b+w_c): the energy balance of an Edwards-type
closure, positive kicks and losses, energy kept. OG: mu_a = -c^2 sum_t A_a (A_b E_c + A_c E_b)/(w_b+w_c): direct interaction with exponential memory matched at zero frequency
(Edwards has w_a+w_b+w_c there). So O at rung 1 is a pair closure of the known family. S: orders 1+2 give (1 + mu_a/w_a) n_a(E_a-F_a) = c sum A_a T_t: the same with an extra factor
between 1 and 2 per swirl, so **energy isn't kept between swirls at a finite rung**. It isn't one of our closures. O keeps energy at every rung (each order of R vanishes).
At rung 1 each trio enters by squares only: twins can't differ. The product of four different trios first enters at order 4.

## 2. Program checks (a form that fails one is not scored until the program is right)
1. Weak coupling: |ln h - exact| must fall by about 2^(2r+2-2) = 2^(2r) for each halving of c relative to h ~ c^2 (accept slope within 0.5 of 2r, r = 1, 2, 3), O and S.
2. One temperature: |E/F - 1| < 1e-9 at every rung, every form.
3. One trio: own exact solve (high-degree polynomials, two degrees agreeing) for 12 made-up trios at half memory; also one trio against a random run of my own.
4. The order series computed a second way: raw moments with separate code, or a circle in the complex lam plane; agree to 1e-8.
5. Osmund's h against my own high-degree solve on 3 nets.

## 3. Lines, per form, 40 nets, both twins (error W_r = larger |ln(h_r/h_true)|; step s_r = larger |ln(h_(r+1)/h_r)|)
The h_true are good to 0.02 to 0.3%, so the spread that counts is that of 40 nets (about +-3 in a count of 30).
| Line | asks | pass | fail | no decision |
|---|---|---|---|---|
| L1 control | s_3 <= s_1/2, or s_3 < 0.01 | >= 30 nets | < 24 | 24 to 29 |
| L2 right answer | median W_4 | <= 0.05 | > 0.05 with the 90% resampling interval wholly above | else |
| L3 worth climbing | W_4 < W_1 | >= 27 nets | <= 20 | 21 to 26 |
| L4 error bar | error of rung 4 <= step 3 to 4, both twins | >= 30 nets | < 24 | 24 to 29 |
Changes to the author's lines, with reasons: the "or < 0.01" clause (else a net that is already right after rung 1 fails); a no-decision band; L3 and L4 added.
**Settles on a wrong answer:** L1 pass while W_4 > 2 s_3 in more than half of the nets that pass L1. That hits the core (the step is meant to be the error).
ALIVE: all four pass. FORM DEAD: L1, L2 or L4 fails, or rung 4 has no answer in more than 10 nets. L3 alone failing: not worth its cost, parked.
CORE (on six-swirl nets at half memory only): dead if O and S, with G and P, all fail for the same reason; otherwise parked.
Baselines: (i) rung 1; (ii) the bare weak-coupling series in c^2 to the same order (mu = Q = 0); (iii) its [2/2] Pade sum. If rung 4 does not beat (iii) in >= 27 nets: the self-chosen mu, Q bring
nothing over a textbook resummation (reported, kills nothing).
**Sign twins:** nets with |D_true| > 0.03. Per rung: sign right in how many; |D_r - D_true| <= |D_true|/2 in how many. Sign counts as carried at the first rung with >= 90% right.
**4. Choice against step:** share of nets where |ln h(G) - ln h(P)| at rung r exceeds the step r-1 to r (and the same O against S). More than half at rung 4: the step is not the whole error.

## Would these lines kill a model known to work?
toy.log: one variable with x^4. The published convergent choice (mu such that the *last* order vanishes) has ln errors -0.075, -0.002, 0.002 at orders 1, 3, 5: it passes L1 to L4. The page's demand (sum of orders,
or each order, leaves R unchanged) gives -0.075, -0.14, -0.25 there and has no solution at even orders. This is a warning, not a verdict: 1-D, equilibrium, another nonlinearity.
As a comparison without verdict I run the published choice on the nets too (**V**: order 2r of R and of int G vanishes; answer is the sum).
A failure at half memory hits the form; whether the series is good at weaker pushing is looked at on practice nets only.
Practice nets: seeds 5001 on. The 40 are run once per form. Solves with walls: none.
