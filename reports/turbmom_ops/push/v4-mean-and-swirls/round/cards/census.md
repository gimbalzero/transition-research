GROWER REPORT  idea=Census  commit=a9ab03fb3b839abf60c3fab75eeb009022b1ac8f
Gerda. All numbers are screen-grade. I ran no wall flow and no flow between walls, and wrote no repository files.

**Core, restated.** Take every state that could stand still in some moving frame. Count each once. U is their plain average and k is half the average of |u−U|². For this to hold in nature, a long time average must equal an unweighted count over frozen states, unstable ones included.

**Everyday picture.** A census of every way the furniture could balance. The mean room is their average.

**Carried.** The list. Nothing is modelled.

**What the small exact systems say first.** As a finite-system identity the claim is false. What is still untested is its large-box version (F2).

## Forms kept (one object, two readings; I found no independent third)

**F1, the list (algebra).** Truncate to N modes. Solve F_N(u,c)=0. Then U_N = (1/K)Σu_k and σ = −(1/K)Σu′u′. Take N to infinity.

**F2, the typical state of a large box (counting, variational).**
- Let N[U] be the number of roots with mean profile U: ∫dq δ(F(q)) |det DF| δ(U−mean q) (Kac-Rice).
- Let Σ[U] = lim ln N[U]/area. Then U = argmax Σ.
- This follows from F1 if the count concentrates on one maximum. That is an assumption: two equal maxima leave U undefined.
- What it gives: a randomly drawn steady state of a wide box already has the turbulent mean.

**Inputs and constants.** ν, geometry, forcing (pressure gradient for channel and pipe, wall speed for Couette) and Ω. No constants. No term is set by plain shear, because there are no terms.

**Choices, and what forces each**

| Choice | What forces it |
|---|---|
| Positive weights | Exact: k ≥ 0 |
| Weight blind to stable directions | Exact: adding a slaved variable y′ = −γ(x)(y−g(x)) adds no physics. This removes 1/\|det\| |
| Weight multiplies for uncoupled copies | Exact. This removes 1/Σ(growth rates) |
| Weight exactly 1 | **Not forced.** With the three above and no time unit, a product over unstable eigenvalues of any dimensionless function survives (for example c^m for m unstable directions). 1 is the only one that needs no choice |
| Only steady or travelling states | The core. Periodic states are left out |
| A continuous family counts once | Convention. **Gap** (below) |
| Pressure gradient fixed rather than flow rate | Each root then obeys the same momentum equation |
| Box lengths, truncation | **Gap.** Intended to go to the limit |

**Exact properties**
- An equal mixture of steady states is an invariant measure. So momentum balance, every steady identity, every bound valid for invariant measures and Reynolds-stress realizability hold automatically.
- No forcing, or below the energy-stability Reynolds number: the only root is laminar, so the answer is exact.
- Wall: every root satisfies no-slip and continuity, so −u′v′ ~ y³.
- Channel centre: symmetric partners give σ_xy = 0 with k > 0.
- No viscosity: Euler has continua of steady states, so there is no list. ν→0 must be taken after N.
- Change of frame: the wave speed is an unknown, so the list is Galilean-invariant. Ω enters F_N.
- Change of coordinates: the root set and count are unchanged.
- Two uncoupled copies: the pairs multiply, and each copy's average is unchanged.

## Small certified lists
Kuramoto-Sivashinsky, odd subspace, L = 2π/α. This is not a wall flow.
- Method: total-degree homotopy over all 2^N paths, 2 or 3 random seeds, identical root counts each time. It is probability-one complete, not interval-certified. A third of the paths go to infinity.
- E = ½Σb². The time average is over 16 to 32 random starts.

| α (L) | real roots K, N=12 | ln K/L | census E at N=8 / 10 / 12 | time average E (N=12) | census/time |
|---|---|---|---|---|---|
| 0.34 (18.5) | 9 | 0.119 | 0.706 / 0.706 / 0.706 | 2.048 (every start) | 0.34 |
| 0.25 (25.1) | 14 | 0.105 | 1.041 / 1.054 / 1.055 | 1.73 (depends on start, sd 0.39) | 0.61 |
| 0.1729 (36.3) | 35 | 0.098 | 5.99 / 1.59 / 1.32 | 1.61 (1.67 at N=16) | 0.82 |

- The limit in N exists at the two smaller sizes, to 4 digits by the values shown (0.25 still moves in the fourth).
- It is **not converged** at α=0.1729. N=8 has spurious roots (51 of them, E up to 66).
- The census is below the time average in all three. The ratio rises with L, but that is three points, the last unconverged, with different attractor types. It is not a trend to rely on.
- At α=0.34 there is one stable state at 2.048 and the flow sits on it. The census gives 0.71, with the zero state at 1/9.

**Lorenz** (textbook equilibria).
- At r=28 the census gives z = 18, against 23.55 for chaos (prior-art page).
- For 1<r<24.06 the flow sits at z = r−1 and the census gives 2(r−1)/3, with 1/3 weight on a state never visited.

**A two-line case.** dx/dt = x − x³ + h. While there are three roots, the census is their mean, which Vieta makes exactly 0 for every h. The response to forcing is zero.

**The seed's toy** (νx + a² = f, a(ν−x) = 0).
- x̄ = (f/ν+2ν)/3 and ⟨a²⟩ = 2(f−ν²)/3. Momentum balance is exact.
- But every f>ν² puts 1/3 on the unstable laminar root.

## Weaknesses, stated as facts
1. **Below transition.** Wherever nontrivial states exist but the flow is observed laminar, a finite-box census predicts a turbulent mean. Plane Couette has states from Re≈128 against sustained turbulence near 325; pipe from about 773 against about 2040. These four numbers are from memory.
2. **Folds.** Positive weights cannot be continuous at a saddle-node. The mean against Re is a staircase with a jump at every fold.
3. **Different wave speeds.** Two distant travelling structures with different speeds are not steady in any one frame. So one big box does **not** behave as two copies of a small one for travelling waves. This breaks the product property F2 leans on, and channel and pipe states are largely travelling waves.
4. **Families.** A small fixed wall bump turns each circle of travelling waves into periodic orbits, which leave the list however small the bump. Stationary states split into several roots, changing their weight by a factor of 2 or more. The census is not structurally stable.
5. **Dissipation.** On 2D Kolmogorov flow at Re 40, 8952 found steady states peak near dissipation 0.4, against 0.1 for turbulence (prior art, Golden 2026). The set is incomplete and the box small. Chandler and Kerswell's equal-weight average, mostly over periodic orbits, came much nearer.
6. **Log law.** No known simple invariant solution gives it at high Re (prior art).

**Repair inside the core.** The assumption that failed in Lorenz, KS and the toy is "an equal count over frozen states equals a time average". No dynamics supplies that. A repair that reweights or filters the list swaps the core. The only repair I found is to claim it in the thermodynamic limit (F2), where laminar and other special states have weight e^(−σ·area) automatically. Weakness 3 stands against that limit.

## Cost between walls
- Unknowns: N is a resolved-simulation count, growing about as Re_τ^(9/4) or faster per unit box.
- Total-degree homotopy costs 2^N paths, so it is impossible beyond toys.
- K itself grows exponentially with size: ln K/L ≈ 0.1 in KS. For walls, my inference is ln K ∝ number of near-wall units, about area × Re_τ². This is not derived.
- One need not list all roots, only sample them uniformly. **No unbiased sampler is known to me.** Newton from random starts weights by basin size. This missing computation is what stands between the card and any channel number.

## Surprising prediction
In a wide box, two disjoint unbiased samples of steady states have the same mean profile. The scatter between single states falls as 1/√area, and that profile is the turbulent one. A frozen state picked blind would give the turbulent drag.

A cheaper, sharper one: in a small plane Couette box just past the first fold, mean drag = (laminar + lower + upper)/3. Published states allow this to be computed. By weakness 1, I expect a simulation there to show laminar flow after a transient.

## Reach and extension
- It is written the same way for channel, pipe, plane Couette, curvature and rotation, since only F_N changes.
- 2-D and 3-D need no extension: the list is of the flow's own equations. Time-developing flows (free jets, mixing layers) have no steady list and are out of reach as stated.

## What would kill it
- **F1 as a finite-box identity:** one certified list whose converged average differs from the time average. The KS rows at 0.34 and 0.25 and Lorenz already are that. F1 survives only as a step towards F2.
- **F2:** KS with L of order 100 or more, sampled without bias, whose converged E per length differs from chaos. Or a catalogue of wide-box states whose mean-profile scatter does not shrink with area.
- **The core:** the F2 failure above, or a proof that the count has no single maximum or no limit.

## Forms tried: 9

| # | Form | Outcome |
|---|---|---|
| 1 | Equal census in a finite box (F1) | Kept as construction; fails as a finite identity |
| 2 | Most numerous profile, wide box (F2) | Kept |
| 3 | Average over all complex roots (a closed algebraic law, no root finding) | Dropped: toy ⟨a²⟩ = 2(f−ν²)/3 is negative below onset |
| 4 | Signed (index) census, continuous through folds | Dropped: Lorenz z = 2(r−1) = 54 breaks the exact bound z ≤ r−1; toy variance of x is −2(f/ν−ν)²<0; KS N=6 index sum is 0 |
| 5 | 1/\|det\| weight | Dropped: fails the slaved-variable test; diverges at folds |
| 6 | 1/Σ(unstable rates) | Dropped: fails two copies, needs a time unit |
| 7 | c^m by unstable count | Dropped: c is a number nothing gives |
| 8 | Stable states only | Dropped: swaps the core; empty where nothing is stable |
| 9 | A census on each point's own region | Not built: the region is a free choice |

## Script behind the table (numpy; my scratch copy is removed)
```python
# u=sum b_k sin(k a x), q=a*k, F = (q^2-q^4)*b - Q(b,b)
for i,j in 1..N:  c=j*a/2
   if i+j<=N: Q[i+j,i,j]+=c
   d=i-j
   if d!=0:   Q[|d|,i,j]+=c*sign(d)
Q=(Q+Q^T_ij)/2
# roots: rows scaled by s=1/(1+q^4); H=(1-t)*g*(b^2-1)+t*s*F, g=exp(2*pi*i*rand)
# 2^N starts b=+-1; RK4 predictor + 3 Newton, adaptive step; keep finite endpoints with residual<1e-8,
# real if |Im|<1e-7, merge within 1e-6
# time average: ETD-RK2, dt=0.05, T=600 (N=12,16), first fifth discarded
```

## Lab book entry
- **Question:** can an unweighted list of steady states be the mean flow and swirls?
- **Reasoning:** exact demands on the weight (k≥0, slaved variable, two copies), then certified small lists.
- **Outcome (screen-grade):** equal weight is not forced, only unchosen. The finite-system identity fails.
- **What broke:** "an equal count equals a time average".
- **What it taught:** any weighted mixture of steady states passes every exact identity, so identities cannot test it. Two-copies and slaved-variable tests are cheap filters for any weight. Travelling waves with unequal speeds do not compose.

## QUESTIONS FOR THE LIBRARIAN
1. Has anyone here computed a complete root list in a truncation and compared it with time averages?
2. Is there any earlier treatment of how states with different wave speeds combine in a wide box, or of counting continuous families?
3. Is there a committed source for the onset Reynolds numbers in weakness 1?
