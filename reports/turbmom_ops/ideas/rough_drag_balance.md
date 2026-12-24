# Can a drag balance on the elements give onset and width of the roughness transition?

One page, paper only, not judged. Asked by the coordinator after A137 failed ([S-ROUGH-B](../b1d/screen_rough.md)). Numbers:
[`turbmom_rough_drag_balance.py`](../../../validation/turbmom_rough_drag_balance.py) (`.log`). **Nothing was compared with the cubes** or any row. The only
comparison is with the printed fit to sand.

**Closed 2026-12-22:** z could not be had from geometry ([rough_reference_height.md](rough_reference_height.md)). The bound of section 2 stands.

**Answer when written: not yet.** It gives a mechanism for the width and needs no fitted drag coefficient, but it leaves open one height and how fast the viscous drag
is sheltered. No candidate is proposed.

## 1. The balance

At a reference height z above the zero plane the velocity is U_z. The wall stress is pressure drag on the elements plus sheltered viscous drag:

    1 = U_z⁺² (P + V),   P = ½ C_D λ (λ: frontal area per plan area),   V ≥ 0
    ΔU⁺ = U₀⁺(z⁺) − U_z⁺,   U₀ the smooth profile

- **Smooth:** P = 0 and V = 1/U₀⁺², which is the skin friction of the smooth wall.
- **Fully rough:** V → 0, U_z⁺ → U_∞ = P^(−1/2). By the definition of k_s, U_∞ = B_s + ln(z/k_s)/κ. So C_D and λ aren't needed once k_s is given; what is needed is
  the ratio **c = z/k_s**.
- **k⁺ → 0:** with V unsheltered, ΔU⁺ ≈ z⁺³/(2U_∞²): no linear term, as the conditional Stokes result asks.

## 2. What follows for any sheltering

If C_D doesn't depend on Re, V ≥ 0 gives U_z⁺ ≤ U_∞, so

    (fully rough line) − ΔU⁺ ≤ ln(z⁺)/κ + B₀ − U₀⁺(z⁺)

The right side is the buffer layer's shortfall from the log law: large at z⁺ 10, 0.36 at 30, 0.02 at 60. **A surface can lie below the line only while its
reference height is inside the buffer layer.** Hence:

- *Width.* In terms of k_s⁺ the transition ends near k_s⁺ = 30 to 60 divided by c. Two surfaces with different c end at different k_s⁺.
- *Which side.* Viscous drag that is still there puts the curve above the line. If all of it is kept, the excess is still 1.0 at k_s⁺ 90 (c = 1).

## 3. Against the fit to sand

Shortfall below the line:

| k_s⁺ | sand's fit | most allowed, c = 1 | c = 0.7 | c = 1.5 |
|---|---|---|---|---|
| 10 | 1.27 | 2.39 | 3.38 | 1.38 |
| 20 | 1.10 | 0.85 | 1.53 | 0.36 |
| 30 | 0.75 | 0.36 | 0.78 | 0.11 |
| 40 | 0.47 | 0.16 | 0.42 | 0.02 |
| 60 | 0.14 | 0.02 | 0.14 | −0.02 |

- **With z at the grain height or above (c ≥ 1) the balance contradicts sand** from k_s⁺ 20 on, whatever the sheltering. The published wind-shade model takes its height above
  the crests, so this limit concerns it too, if its pressure term does not depend on Re. I haven't read that paper.
- **With c = 0.7 pressure drag alone comes within 0.05 of sand's fit at k_s⁺ 30, 40 and 60.** This is after the fact: 0.7 was one of three values tried, and no argument here fixes it. It also
  needs the viscous drag gone by k_s⁺ 30.
- A drag coefficient that rises with Re would loosen the bound. For blunt bodies at low Re it falls, which makes things worse.

## 4. Contradictions that stay open

- Colebrook's explanation: equal grains become active together, so uniform sand should switch sharply and mixed grains gradually. But cubes and sand are both of one size, and
  their widths differ. Spread of sizes can't be the only cause. In section 2 the cause would be c.
- Reports that strong positive skewness delays the onset, and that low slope makes the transition gradual, have no place in c alone.

## 5. Which geometry the six rows would need, and whether it exists

| Rows | Needed for c | In the repository | For sheltering (a height map) |
|---|---|---|---|
| grit, 2 | a height of the elements over k_s | k_rms/k_s, skewness, slope | a dataset of the source is registered with a DOI; whether it holds the map is **not checked** |
| graphite, 2 | the same | the same | the same |
| Barros p05, p15 | the same | the same | not known to be published |

**So a model that needs height maps can't be shown to serve all six rows; for Barros's two it probably can't.** A model that needs only a height and simple statistics could: these are in
the repository for all four surfaces, without looking at friction. k_s itself still comes from measured drag.

## 6. What would make it a candidate

1. A definition of z from geometry, fixed by an argument, with sand's own value following from it and not chosen to give 0.7.
2. A sheltering law for V with constants known from elsewhere.
3. Then a line, before any comparison. The cubes have been seen and can only serve as a disclosed check; Ma, Alamé & Mahesh stays the one independent test.

If 1 can't be met, c is a number fitted per surface and the route is closed.

**Count:** 4 (c = 1, 0.7, 1.5, and the balance with all viscous drag kept), on sand's fit.
