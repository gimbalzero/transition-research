# ZPG boundary layer, C_f and H for Re_θ 4000–50000, wall shear measured by oil-film interferometry (Result 95 target)

Committed before any Result 95 march (Result 95 task item 1).

## Sources
1. **Primary C_f.** H. M. Nagib, K. A. Chauhan & P. A. Monkewitz, "Approach to an asymptotic state for zero pressure
   gradient turbulent boundary layers", Phil. Trans. R. Soc. A 365, 755–770 (2007), doi:10.1098/rsta.2006.1948.
   Table 1 ("Coles–Fernholz 2", modified): **C_f = 2 [ (1/κ) ln Re_θ + C ]^-2, κ = 0.384, C = 4.127**, fitted to the
   oil-film wall-shear data of the NDF tunnel (IIT, Re_θ about 9000–70000) and the KTH MTL tunnel (Österlund,
   Re_θ 2500–27300). Read from the reproduction of that table (fig. 2) and figure (fig. 1) in Nagib, Monkewitz &
   Sreenivasan, arXiv:2312.01184 (v4, 2024). The 2007 paper itself was not obtained (publisher site; not retried).
   **Stated uncertainty**: "oil film interferometry to measure wall-shear stress with an accuracy in the order of
   1.5%" (arXiv:2312.01184, p. 1; also H. Nagib, Stockholm lecture slides "Oil-film interferometry ... accuracy ~1.5%",
   indico.fysik.su.se event 2058). Figure 1 shows the individual NDF points scattering about the fit by up to about
   ±3% (one point at Re_θ ≈ 50700 about 5% low).
2. **KTH oil film and profiles.** J. M. Österlund, *Experimental studies of zero pressure-gradient turbulent
   boundary-layer flow*, PhD thesis, KTH Stockholm (1999), https://www.mech.kth.se/~jens/zpg/art/zpg.pdf, eq. (3.50):
   KTH oil-film fit κ = 0.384, C = 4.08; paper 1 of the thesis (Österlund, Johansson, Nagib & Hites, Phys. Fluids
   2000): "The reproducibility of c_f obtained with this technique was ±1%". Profile database
   https://www.mech.kth.se/~jens/zpg/ (`zpg_v1.tar.gz`, 70 hot-wire profiles, X = 1.5–5.5 m, U_e 10–54 m/s,
   Re_θ 2533–27320), downloaded 2026-12-10 to `data/sources/oster_zpg/` (gitignored). Each file states Re_θ, c_f
   (the KTH fit, about 0.4% above eq. 3.50 as printed), δ* and θ; `osterlund_cases.csv` keeps those scalars,
   H = δ*/θ. The near-wall integration of δ*, θ below the first hot-wire point (y+ ≈ 5) is the author's.
3. **Secondary.** Vallikivi, Hultmark & Smits 2015 (HRTF), `data/bl_hrtf_vallikivi2015` (C_f not an independent
   wall-shear measurement; H from NSTAP and Pitot profiles). DNS stations of Result 88 (`data/bl_dns`, Re_θ ≤ 4061)
   are kept for continuity.

## Definitions
Re_θ = U_e θ/ν; C_f = 2 τ_w/(ρ U_e²); H = δ*/θ. Incompressible, zero pressure gradient, flat plate.

## H target (no published relation obtained)
No H(Re_θ) relation could be read from an obtained source. The target is a one-constant fit
H = 1/(1 − c √(C_f/2)), C_f from the primary relation, to the measured profile H of two independent
facilities: KTH (all 70 profiles) gives c = 7.229 (rms scatter of the profiles about the fit 0.66%, max 1.38%);
HRTF (NSTAP and Pitot, the 4 cases per probe with Re_θ < 60000) gives c = 6.979. **Target c = 7.104** (mean). The
form is exact for any profile, H = 1/(1 − G √(C_f/2)) with Clauser's G = ∫F² dη / ∫F dη, F = U_e+ − U+; taking G
constant (defect-law similarity) is the assumption; its value here is from data, not from a paper. (Monkewitz, Chauhan & Nagib, Phys. Fluids 19,
115101, 2007, give a relation of this form; its constant is remembered as 7.11 but was not verified, so it is not used.)

## Table (`targets.csv`, from `python3 -I make_targets.py`)
| Re_θ | C_f (primary) | KTH fit (C 4.08) | HRTF NSTAP / Pitot | H (target) | KTH-fit H / HRTF-fit H |
|---|---|---|---|---|---|
| 4000 | 0.0030219 | +0.37% | — | 1.3815 | +0.68% / −0.67% |
| 8000 | 0.0026387 | +0.34% | — | 1.3478 | +0.62% / −0.61% |
| 15000 | 0.0023508 | +0.32% | +0.54% / +0.57% | 1.3220 | +0.57% / −0.56% |
| 27000 | 0.0021222 | +0.31% | +0.92% / +0.94% | 1.3011 | +0.53% / −0.53% |
| 50000 | 0.0019166 | +0.29% | +1.29% / +1.28% | 1.2819 | +0.50% / −0.49% |

Spread: C_f between the three relations 0.3–1.3% (all above the primary); H between the two facilities ±0.5–0.7%.
Re_θ 50000 is inside the NDF oil-film range (to about 70000) but beyond the KTH range (27300); the H target at
50000 rests on HRTF profiles (Re_θ 46732, 50696) and on the KTH fit extrapolated.

## Consequence for scoring
C_f: primary relation, band **±1.5%** (the stated oil-film accuracy; Result 95's primary reading); alternate reading
±3% (Result 95's default when no band is stated, and about the NDF point scatter), reported as well.
H: target column above, band ±2% (Result 95's criterion); the facility spread (±0.5–0.7%) is inside it.
