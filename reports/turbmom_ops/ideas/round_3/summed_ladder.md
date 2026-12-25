# Summed ladder: counting for mutual action, and three tests (Folke, 2026-12-25; unjudged, screen-grade, by the maker)

**All three tests pass as fixed. What passes is close to the exact expansion itself, not a closure. My short form F2 (rungs n w, and its "four last 0.85 as long as three") is wrong for mutual action, as Isolde found.**

Scripts and the rule, in `ladder/`: `rule_and_tests.txt` (written before any run), `t.py` (tests 2, 3), `rc.py` (random coupling); about 1 minute in all. Not blind: I knew 1, 2, 4, 6.5 and had three low moments by hand.

## (1) The rule
A rung is not a number of members. It is what the exact operator L makes from the rung before, orthogonalised: K_(n+1) = L K_n + a_n K_(n-1), a_n = |K_n|²/|K_(n-1)|². **A state is a polynomial in the field, not a genealogy: all paths to one monomial are added before squaring.** Mutual action: L splits a member into the two that drive it, or merges two into one. In random coupling with many members, different birth trees are different monomials and only siblings merge back.

## (2) 1, 2, 4, 6.5: pass
Closed walks on the birth trees give moments 1, 1, 3, 17, 159 and a_n = 1, 2, 4, 6.5, then 9.7, 13.5, 18.0. Isolde's numbers come out; the rung is not integer because a balanced tree is reached two ways. By hand, f' = -∫f² f (direct interaction) gives the same moments to 159.
**Is that equation exact there?** Simulated random coupling, one draw each, against it:

| time | N=30 | N=60 | equation | rungs n w |
|---|---|---|---|---|
| 1.5 | 0.339 | 0.332 | 0.313 | 0.325 |
| 2 | 0.141 | 0.126 | 0.105 | 0.135 |
| 3 | -0.009 | -0.026 | -0.042 | 0.011 |

The gap shrinks about as 1/N. Consistent with exactness (Kraichnan 1961, from memory); not a proof. At times below 2 the sizes are too small to tell the two curves apart well.

## (3) Three components, non-commuting random stirrers: pass
dx/dt = g × x, three Ornstein-Uhlenbeck components of strength σ, correlation time 1. Time τ = ∫⟨x(t)·x(0)⟩/3. Depth N keeps N stirrer levels, nothing added.

| σ | τ4 | τ5 | τ6 | direct average | τ6 off | exact (depth 16) |
|---|---|---|---|---|---|---|
| 0.5 | 2.6680 | 2.6676 | 2.6676 | 2.70 ± 0.03 | -1.3% | 2.6676 |
| 1 | 1.050 | 1.041 | 1.042 | 1.044 ± 0.016 | -0.2% | 1.042 |
| 2 | 0.563 | 0.503 | 0.523 | 0.526 ± 0.012 | -0.5% | 0.518 |

Steps shrink at all three; curves within 0.008. **Limits:** this stirrer is given from outside, so it tests depth convergence, not the mutual rule; it is the standard matrix continued fraction and was likely to pass. At σ = 2 depth 4 is 8.5% from exact. A frozen stirrer was excluded beforehand (its three strengths are one case rescaled, and it does not decay).

## (4) Uniform carrying: pass, by identity
The uniform-shift generator, i Σ c·k_i, commutes with L and members' wavenumbers add to the start's. A trio starts with total zero, so every K_n is annihilated. No computation. For a slow large swirl (small q) it needs the "add before squaring" clause: coefficients Σ c·k_i × (field at shifted waves) then fall as q. **Counting by birth trees, which gives (2), would fail here** in a real flow, as direct interaction is known to. No single test exercises mutual counting and coinciding monomials together.

## What this does not give
- **The rule is the exact Mori-Lanczos expansion**, so rung n costs the n-th level of the hierarchy. Nothing is saved.
- **No time from finite depth without an outside decay.** In equilibrium with no damping, stopping at depth N makes the zero-frequency value alternately 0 and infinite. My "no terminator needed" holds only for the limit at non-zero frequency, taken first. Test 3 has the stirrer's own decay, which hides this.
- **Equilibrium only.** The down step is the adjoint of the up step there. A driven inertial range has a source, the same gap that closed F3.
- a_n grows faster than n (seven terms, about like n²), at the edge of what the uniqueness theorem covers. Linear growth of √a_n is the published expectation for chaotic many-body systems ([Parker et al.](https://arxiv.org/abs/1812.08657), from memory).

So the form survives these tests as a way to **organise** the ladder, and I see no route from it to a turbulent flow without a further physical statement about the high rungs. Whether that statement exists (a_n's large-n law, derived rather than chosen) is the open question; an examiner should pose it, not me.
