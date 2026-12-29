# Lines: Gaussian rest given the relative velocity (form H), first check (Tyra, 29 December 2026). Pushed before the program. Screen
**Claim in words.** Given the relative velocity g of two particles at distance r, the rest of the fluid is as in a Gaussian field with the true pair averages. Then the average push A(g; r) follows from the pair averages by integrals: a quadratic form in g minus its average, for pressure

    A_p = (1/r) [ alpha g g_n + beta n |g|² + gamma n g_n² - n const ]

with alpha, beta, gamma computed, not chosen. Three variables only: r, g_n, |g|. It differs from pair_r.md by the constant and by where the numbers come from.
**The exact demand that can fail.** Pressure gives <A_i g_j> = 0 in round turbulence. Between the sizes, with the four-fifths law and its partner, that needs **alpha = 0 and gamma = -(5/3) beta** (two lines of algebra from pair_r.md, demand 2 without viscosity).
**Computed.** Gaussian fields with energy per wave number as k^(-5/3) over the widest range the net allows; alpha, beta, gamma from < (a(x+r)-a(x))_i g_j g_k > and the pair averages; read along an axis at distances well between the ends. Nets 64 and 96. Controls: 3-point averages odd in r; the tie of a round field between components along and across within 2%.
| Outcome in the middle of the range, both nets | What we do |
|---|---|
| |alpha| > 0.2 |beta| | **out in this form:** its pressure makes or destroys energy as soon as the chances are lopsided |
| |alpha| < 0.05 |beta| and gamma/beta within 0.1 of -5/3 | a finer check, then the steady equation in three variables |
| otherwise | can't tell |

*By-product, no line:* the same numbers show how large the push is that ordinary pairs feel. **Choices:** Gaussian rest (the claim); given g alone, not both velocities (nothing forces it); k^(-5/3) for the check.
