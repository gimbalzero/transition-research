# H7 draft (line `wildcard`, paper first; NOT a derivation entry yet, NOT judged)

**Status:** working draft written after a24/a25. Nothing here is evidence; the numbers quoted are carried facts or
screen-grade readings named as such.

## 1. What the a17 statistic measures, in words

At a point of a thin shear layer, with τ the total shear stress and l_m = √τ/|U′|:

- b = l_m U″/U′ is the mean-profile curvature over the mixing length.
- g = √(−l_m² τ″/τ) = l_m/ℓ_τ, where ℓ_τ = √(τ/(−τ″)) is the radius of curvature of the stress profile, on concave
  points.

The statistic g_sep/g_wall at matched (a, b) asks one thing: is the mixing length larger, relative to the width of
the stress profile, than in an attached layer with the same mean-profile shape? A value of 1.6 means l_m/ℓ_τ is about
60% larger than in the attached layers.

## 2. Carried and screen-grade facts it has to fit

| Flow class | Statistic | Source |
|---|---|---|
| Attached ZPG/APG layers | 1 (by construction) | a17 reference |
| DNS mixing layers (RM94), wall-free | 1.46-2.24 (≥ 1.40 in all windows) | a24, frozen run |
| Round jet (HCG fits), digitised plane jets | 1.69-1.93; 1.0-2.8 | a24 |
| Mehta measured mixing layers r = 0.5…0.9 | 1.72 … 1.05, window-unstable | a24 |
| Smooth-crest separations (hills, hump, curved step, 29 Xiao hills) | 1.4-2.4 | a17, a18, a23 (carried fact 21) |
| Sharp-edge step DNS, x/h 6-7 | about 1.1 | a17 |
| Flat-plate bubbles (Coleman A-C), r_b < 0.01 | 0.64-0.77 | a20, a22, a24 |

Facts about order and dependence:
- Excess is largest just after separation (a19). It is not graded by K_max (a23).
- Ordered by d_wall/δ_ω, pooled and within-case (a24 Part 2). Not ordered by it across classes: curved step 1.45 and
  Coleman 0.68 at equal 0.64.

## 3. Candidate reading

The excess marks a stress-carrying layer whose turbulence is produced by an inflectional free shear layer. Its absence
marks turbulence produced or held by a wall layer:
- the attached layers;
- the flat-plate bubbles, where the lifted boundary layer keeps its structure over a shallow, nearly stagnant bubble;
- the step near reattachment, where the layer is being rebuilt as a wall layer.

## 4. What must be derived before it becomes a hypothesis

1. A transport equation, or a ledger of assumptions, for a production-history scalar φ (say, the fraction of k
   produced where U″ changes sign within l_m of the point). It must reduce to the attached value in parallel wall flows
   (R-requirements: bit-identical there), and it must be computable in 1-D and 2-D (R11).
2. The map from φ to l_m/ℓ_τ, or to the D53-surviving l_m/b_uv. This is the closure assumption and must be named as
   such.
3. The a19 tension. The excess is largest early. H7 must say why the earliest stations, which should be the most
   inherited, read the highest. A possible answer: the a17 window at the stress peak sees only the thin new layer from
   the first station. This has to be checked on the station geometry (window width against the new layer's thickness)
   before anything else.
4. A blind prediction on a flow not yet read. Candidates:
   - a boundary layer separating from a sharp edge into a large cavity (the new layer is fresh, and the inherited
     layer is thin against it);
   - a wall jet: the outer layer is a free shear layer and the inner layer is a wall layer, so H7 predicts the excess
     on the outer side only.

   The committed wall-jet data (`data/wall_jet_gupta2020`, `data/wall_jet_ercoftac`) have not been read by this line.
   **A wall jet is a clean blind test:** two layers with one wall, and H7 predicts which one carries the excess.
