LIBRARIAN REPORT  commit=d582d75
Vera, fifth batch: "birthmark". Jets, plane wake and mixing layer are in words only. Noted on the hst pages: in this batch I excluded every file with "hst" in its name from my searches.

## Short answers
1. **No carried `k l^m` and no `C_eps2 = 7/4` found.** Invariants have been used to set a decay constant, and several history variables have been run.
2. **C_mu depending on P/eps: yes, in a closed-form screen with measured shapes, on free flows only.** Not the channel core. I found no C_eps1 depending on P/eps.
3. **The note points to Result 64.** It reports the spectrum's inertial range and no large slow reservoir in the energy budget. It did not analyse coherent motion.
4. **Yes, once, for a flat plate:** Result 47. I found none for a disk or round body.
5. **Transported quantities: yes. Different physical starts on the round wake: not found.**

## 1. Invariants, C_eps2, origin and memory variables

**Invariants**
- **D79** (`turbmom_derivations.md`, `validation/turbmom_d79_canonical_constants.py` and `.log`): `u² L^m` constant with `eps ~ u³/L` gives n = 6/5 (Saffman, m = 3) or 10/7 (Loitsyansky, m = 5). Used to fix the decay constant of a k-omega host, Saffman chosen and Loitsyansky carried beside it. By my arithmetic the second corresponds to `C_eps2` = 1.70. It is a constant, not a carried mark.
- **Near 1.75:** only RNG's 1.7215, quoted from memory in D84.
- **Decay data** (`data/decay_exponent_review`): the most precise entry is 1.18 ± 0.02 (passive grid). Nothing is fitted to it.

**History variables that were run**

| Form | Where | What came out |
|---|---|---|
| nu_t relaxing along the flow, lifetime in turnovers | R14, then R15 | helped the boundary layer; an edge cap later did the same job |
| H-sigma: stress intensity relaxing along the flow | R41, R47, R48 | helped jets; made boundary layers worse |
| Carried length relaxing to the wall length, and engulfment | R53, R54 | wall flows kept; jets and wakes not reached |
| Is the generator's memory a length or a velocity? (data only) | R71 | within one class forcing changes `sqrt(k)`, not `L_nu = nu_t/sqrt(k)`. Across classes `L_nu`/width differs; round wake 0.25 to 0.42 |

**Round wake, transported closures** (`turbmom_results/R62.md`), measured S 0.27 to 0.68:

| Closure | S | u'/u0 axis / max (measured 1.0 to 1.2 disk, 0.5 to 0.6 DNS) |
|---|---|---|
| R50 carried intensity | 0.038 | 0.00 / 0.24 |
| H-sigma | 0.040 | 0.00 / 0.37 |
| R53 carried length | 0.059 | 0.36 / 0.56 |
| R54 engulfment | 0.170 | 0.68 / 0.68 |
| k-omega 2006 (march) | 0.042 | 0.25 / 0.76 |
| S-A (march; still rising at r½ 32) | 0.164 | none carried |

The page's reading: carrying intensity is not enough; the round wake's eddy length relative to width must also stay large, and no closure there holds it.

**Related derivation:** D21 finds the round wake marginal. Where production vanishes, turbulence can decay exactly as fast as similarity needs, so S follows what the generator left; sensitivity to the start goes as `eps/P`.

## 2. C_mu or C_eps1 depending on P/eps

**Result 65** (integral closed form with measured shapes, no solve; one constant set on the plane wake):
- Forms: `C_mu = a1²/(P/eps)` with `a1` constant, and the weak-equilibrium LRR-IP value (Rodi), c1 1.8, c2 0.6. F1a's `phi(r)` has the same LRR-IP shape.
- With the measured intensity `q` given as input, the LRR-IP form put the round wake at S 0.59 (disk, measured 0.68) and 0.24 (DNS, measured 0.27).
- **Without `q` there is no self-similar round-wake root** in either form.
- Jets came out 1.5 to 1.7 times too fast, and the wake-to-jet ratio was outside its range.
- `a1` = `-uv/k` is 0.244 (round wake, disk) and 0.321 (DNS); across flows it is not ordered by P/eps.

**Channel core:** not tested in R65, and I found no other run of a `C_mu(P/eps)` there. A data note (`lines/wildcard/sketches/a30_lm_over_L.log`, channel Re_tau 550 to 5200) shows P/eps near 0.03 to 0.05 at the centre.

**Published:** Rodi's `C_mu(P/eps)`, used by Launder, Morse, Rodi & Spalding with a layer-averaged P/eps, not a local one, per our prior-art reports. That averaging matters for a channel core. The constants were not read at source.

## 3. What the data note refers to
`data/round_wake_johansson2003/README.md` and Result 64:
- **Paper's finding:** mean-deficit shapes collapse, but growth depends on initial conditions. Disk (Re_theta 7300) S = 0.679 with u'max/U0 = 1.13; DNS from a Gaussian start with noise (Re_theta 1240) S = 0.267 with 0.60.
- **Disk centreline spectrum:** follows -5/3 for k1 delta* 3 to 15 (fitted slope -1.77). Its integral is about 0.57, not 1, so the normalisation is uncertain. Integral scale `L11` = 0.64 r½ on the renormalised reading.
- **Budget:** 87 to 91% of dissipation comes from stored energy in the disk wake (DNS 67 to 75%); `L_eps` = 0.59 to 0.86 r½. The page finds no slow, large meandering reservoir in the budget.
- **Not analysed there:** any shedding or meandering peak. Only u' was measured.
- **From memory, unverified, not in our reports:** Johansson & George's later proper-orthogonal-decomposition work on this disk wake reports low azimuthal modes (m = 1, then m = 2) dominating. Needs a prior-art check before use.

## 4. A body's birth state computed from the body
- **Result 47, flat plate:** version 1's own zero-pressure-gradient boundary layer was marched to the trailing edge (Re_theta 900, H 1.468, c_f 0.0042; measured 900, 1.46, 0.0048), mirrored, and its stress used as the initial carried intensity. No measured wake value entered.
  - The march over-spread the plane wake near the body; the page traces this to the free-shear length's dependence on the profile tail.
- **Disk, sphere, cylinder:** nothing found. The separated 2-D solves compute shear layers from geometry, but I did not read them for this.

## 5. Different starts

| Case | Starts | What happened |
|---|---|---|
| Round wake march (R62) | one initial deficit | settles for most closures; no second intensity or length tried |
| Plane wake march (R47) | initial intensity 0, 1 and 4 times | the initial turbulence level was forgotten; a mean-flow transient persisted |
| Round wake, S-A and SST similarity solves (`b1d/solver_verification_free.md`) | SPEC's two starts | one turbulent solution |
| Round wake, k-omega 2006 | the same | both unconverged |
| Round wake, version 1 (no transport) | the same | 0.0381 from both |
| Round wake, stress model, **manufactured** test problem (`b1d/rsm_free_shear.md`) | two starts 2% off | the discrete problem has more than one solution |

- **The SPEC starts are iteration guesses** (an eddy viscosity and ten times it, SPEC section 4) for a similarity solve. They test uniqueness of the self-similar state, not two births marched downstream.
- So the card's claim that two births stay apart has no counterpart here, for or against.

## Search record

| Question | Terms | Main hits |
|---|---|---|
| 1 | `k l^m`; Saffman, Loitsyansky; C_eps2 1.75; memory, history, origin, initial condition | D79, D21, R14, R41, R47, R48, R53, R54, R62, R71 |
| 2 | C_mu, C_eps1 with P/eps; Rodi; weak equilibrium; channel core | R64, R65, D22, prior-art reports |
| 3 | spectrum; coherent; meandering; shedding; Strouhal | data README, R64, `neg_initial_conditions.md` |
| 4 | near-wake solve; inflow from body; trailing edge; disk | R47 |
| 5 | round wake with start, initial, inflow; two starts | R62, free-shear solver verification, `rsm_free_shear.md` |

**Not searched or not read:** files with "hst" in the name, score and run files (beyond the grep lines for version 1's round-wake solve), sealed or injection files, the spectrum CSV itself, the PDFs, other branches, the web, most code, and the long lines my searches truncated.
