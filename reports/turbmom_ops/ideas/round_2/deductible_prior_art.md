Prior art, stage BEFORE: the deductible, form F3g (c02e38f5)

## 1. Already known?

The law as a whole was not found. Its parts have relatives.

| Part of F3g | Nearest published | Difference |
|---|---|---|
| Eddies summed from above, density h⁻³ | Townsend 1976; Perry & Chong 1982; Perry & Marusic 1995 ([review](https://people.eng.unimelb.edu.au/imarusic/publications/Edited%20Papers%202019/annurev-fluid_Marusic%20and%20Monty%202019.pdf), pp. 53–59 read) | They sum eddy velocity fields, weighted by an eddy-shape function, to get stresses. The card averages τ alone and uses it as a mixing-length velocity |
| Smallest eddy | Perry & Chong: 100 wall units (review, p. 54) | A fixed height, not h√τ(h) = A |
| Condition h√τ/ν = A | Kays 1971 reports Andersen's critical ℓ√τ/ν ≈ 33; Nickels 2004 implicit edge, critical value ≈ 12 (both from our earlier reports, Nickels secondhand) | Used for damping or an edge, not as the lowest birth |
| Viscosity cutting eddy transfer | Gioia et al. 2010 ([preprint](https://arxiv.org/pdf/0909.2714), read in full): mean profile from eddies of size y with a dissipative-range factor; κ = 0.42, β_d = 1, β_e = 4 | One eddy size, spectral cut, local ε; no size tail, no stress from above |
| R = 1−(1+1/(1.5Θ))^(−3/2) | Lomax/Pareto excess-of-loss retention (actuarial, from memory, unverified) | Not found in wall turbulence |
| Low-Re damping tied to stress gradient | Huffman & Bradshaw 1972 (abstract via search: sublayer more affected by stress gradients or transverse curvature) | Local gradient, no average above |

**Known failures and limits.** The review says the attached-eddy model is inviscid, conceived for high Re, and never fully implemented as a RANS model, partly because eddy geometry is not known a priori. The viscous mesolayer is where it needs extension. Perry & Marusic needed a second (wake) eddy family for pressure gradients.

**Untried (low to medium confidence).** A mixing length with a from-above, h⁻³-weighted stress average, a Pareto retention curve and a self-set floor. Not read: Townsend's book, Perry & Chong, Perry & Marusic Part 1, Perry, Marusic & Li 1994 (its stress convolution with a velocity-scale weighting could be the closest work), Pope.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Perry, Marusic & Li 1994 / Perry & Marusic 1995 attached-eddy closure (not read in the primary); for viscous eddy transfer, Gioia et al. 2010
difference: mixing length whose velocity is an h^-3 average of total stress above y, with a Pareto retention curve and floor h*sqrt(tau)=A; nearest work not excluded
would_change: a published near-wall length or velocity scale averaging the stress over eddy heights above y would give N1
```

The floor condition and its cutoff, taken alone, are N1.

## 2. Our archive

| Words searched | Hits (under `reports/`) |
|---|---|
| attached eddy, birth height, heavy tail, size distribution, hierarchy | `turbmom_derivations.md:1697` and `:1741` (stress only, as ∫I(y/λ)dλ/λ); `turbmom_ops/ideas/v2_wall_layer_shape.md:75-80` (sum over eddies h ≥ h₁; shape not determined); `ideas/round_2/librarian/02_batches_4_and_5.md:39-44` |
| outer stress, stress above, stress average, τ(h) | `turbmom_results/R13.md:9` (mean over [y,(1+c)y]; boundary layer not repaired); `ideas/v2_low_re_damping.md:146-158` (stress at one edge); librarian file lines 7-24 (cites R80, R81, same-round F2 and F2b; I did not reopen R80/R81) |
| minimal flow unit, laminarise, floor, edge of damping, no turbulent | `ideas/v2_low_re_damping.md:160-161, 211-212, 346` (onset 2.598A = 65.5; literature from memory); other "floor" hits in derivations are step floors |
| `discriminator/assumptions.md`: minimal, laminar, floor, attached, stress above, edge | No equivalent row; #11, #101, #102 are nearest |

Paths after the first row's `turbmom_ops/` are under `turbmom_ops/`. No equivalent equation was found in a judged derivation or Result. The floor is the same as S-DAMP-3's edge with a different A (31.4 gives 81.6).

## 3. Lowest Re_τ with turbulence

### Plane channel

| Source and how read | What it states | State, box, duration |
|---|---|---|
| [Tsukahara et al.](https://arxiv.org/pdf/1406.0248), arXiv 2014. Source read, pp. 1–15 of 18 | "Turbulent/transitional state can be sustained in ... 25.6δ × 2δ × 12.8δ in the range of Re_τ ≥ 64". Further decrease below 60 gave laminar flow; limit estimated between 60 and 64. Re_τ uses half width δ and mean wall stress | At 80 in 51.2δ × 2δ × 22.5δ: intermittent oblique, puff-like, quasi-laminar plus turbulent. That structure did not emerge in the two smaller boxes. Averaging time not found. Authors say even the largest box constrains it |
| Iida & Nagano, as cited there | Turbulent at Re_τ 60, "temporally intermittent" | 5πδ × 2δ × 2.5πδ (small) |
| [Shimizu & Manneville](https://arxiv.org/pdf/1808.06479), PRF 2019. Source read, pp. 1–8, 22–27 | Localized bands decay below Re_g ≈ 700; featureless above Re_t ≈ 3900. Re = fh³/2ν², f constant body force, h half height | Mostly 500h × 2h × 250h (checks at half and double), up to 1.5×10⁵ h/U. Intermittent below Re_t |

My conversion (exact from the force balance, not stated by them in these pages): Re_τ = √(2 Re). So 700 → 37; DP threshold 984 → 44; 1200 → 49; 1800 → 60; 3900 → 88.

Caveats, all on a flux basis Re = 3U_b h/2ν, so not convertible to Re_τ without friction data:
- [Xu & Song 2022](https://arxiv.org/pdf/2209.15184) (abstract and pp. 1–3): bands of fixed length are transient, with lifetimes growing with length and Re. They cite sustained bands at Re ≈ 650–660.
- [Gomé, Tuckerman & Barkley 2020](https://arxiv.org/pdf/2002.07435) (abstract, pp. 2–4): in a narrow tilted box (6.6 × 2 × 100), decay and splitting times cross at Re ≈ 965, beyond 10⁶ time units.
- [Song & Xiao 2020](https://arxiv.org/pdf/2007.08882) (pp. 1–3): bands maintained to Re ≈ 500 only with an imposed force.
- Kashyap, Duguet & Dauchot 2020 ([arXiv](https://arxiv.org/abs/2009.06453)): text not obtained; abstract summary only.

### Pipe (Re_b = U_b D/ν)

| Source and how read | Statement | State |
|---|---|---|
| Avila et al. 2011, as stated in [Barkley et al. 2015](https://arxiv.org/pdf/1510.09143) (citing paper, pp. 1–3) | Above 2040, splitting outweighs decay: sustained | Puffs in laminar flow |
| [Song et al. 2017](https://arxiv.org/pdf/1603.04077) (source, pp. 1–3) | Puffs below about 2250; expanding slugs above; strong downstream fronts from about 2900 | Localized, then expanding |
| Moxey & Barkley 2010 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889535), search summary only) | Turbulent along the whole pipe for Re ≳ 2600 | Uniform |

Primary box lengths and durations for 2040 were not read. No source gave Re_τ. My bound: turbulent friction is at least laminar at equal Re_b, so Re_τ (radius) ≥ √(2 Re_b), about 64 at 2040. The actual value is higher.

## Papers to register (`papers.md`)

- ShimizuManneville2019 | Bifurcations to turbulence in transitional channel flow, PRF 4, 113903 | arXiv:1808.06479 | part read
- GomeTuckermanBarkley2020 | Statistical transition to turbulence in plane channel flow, PRF 5, 083905 | arXiv:2002.07435 | part read
- XuSong2022 | Size-dependent transient nature of localized turbulence in channel flow | arXiv:2209.15184 | part read
- SongXiao2020 | Trigger turbulent bands directly at low Reynolds numbers | arXiv:2007.08882 | part read
- Barkley2015 | The rise of fully turbulent flow, Nature 526, 550 | arXiv:1510.09143 | part read
- Song2017 | Speed and structure of turbulent fronts in pipe flow | arXiv:1603.04077 | part read
- MarusicPerry1995 | A wall-wake model, Part 2, JFM 298, 389 | author copy at unimelb | part read
- Existing rows: MarusicMonty2019 now part read (author copy); Tsukahara2014 read pp. 1–15; Gioia2010 preprint read.

## Limits and exposures

- `homepages.warwick.ac.uk` (Avila 2011, Moxey & Barkley copies) did not resolve; it would need allowing in the network settings. PMC showed a browser check.
- Tsukahara's table and figures show friction, bulk values and mean profiles at Re_τ 64–180. I saw them and report none.
- My content searches were too broad. They printed lines from `b1d/rc_table.md`, `b1d/ke_score.md` and `b1d/ke_run1/` and `ke_free_run/` pages, including some standard-model row outcomes and errors. I did not open those files or use the lines.
- The archive files I read also quote friction errors for low-Re rows (`v2_low_re_damping.md`). None is used.
- Web fetch saved PDFs in the session's own tool-results folder, not a `mktemp` directory. Nothing in the worktree was changed.
