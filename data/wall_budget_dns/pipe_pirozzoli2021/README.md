# Pipe dissipation reconstructed from the published DNS balance ratio

Pirozzoli, Romero, Fatica, Verzicco & Orlandi (2021), *One-point
statistics for turbulent pipe flow up to Re_τ ≈ 6000*, JFM 926, A28.
[Article](https://doi.org/10.1017/jfm.2021.727).
[Author preprint](https://arxiv.org/abs/2103.13383).
[2021 mean and stress profiles](https://newton.dma.uniroma1.it/pipe/#g-profiles_2021).

Read the DNS curves of P⁺/D⁺ − 1 from vector figure 13(b) and use
the matching 2021 series A–F profiles. Here D is the positive loss
represented by the figure: ε − ν∇²k. Compute P⁺ using the measured
Reynolds stress and the gradient of the matching mean velocity.
The text writes the signed viscous work, whose negative is this loss.
The plotted P⁺/D⁺ is positive where production is positive.
Recover ε⁺ = P⁺/(1 + ratio) + ∇²₊k⁺, where the radial operator in
wall-distance coordinates is d²/dy⁺² − [1/(R⁺−y⁺)] d/dy⁺.
This uses the plotted DNS balance term and the measured kinetic
energy profile. Compare with the existing reduction at y/R = 0.05–0.90.
Thin the profile and curve grids and recompute the derivatives.

`ratio_*.csv` contains the figure paths over 0.02 ≤ y/R ≤ 0.96,
excluding the axes and near-axis turns of the plotted curves.
`Pipe_profiles_Retau*.dat` contains the six original files from the
archive's `stat/` directory, with trailing whitespace normalized.
The radial stress width uses the annular area weight (1 − y/R), so
linear total shear gives W/R = 1/3.

At y/R = 0.50 the three runs at Re_τ ≈ 1976–6019 give B/D27 of
0.788–0.821. Of 60 points, 58 pass the 2% thinning check. The two
unresolved points are y/R = 0.05 and 0.10 in the Re_τ = 180.3 case.
The smallest radius fractions and the flow axis are sensitive to
reconstructing the budget from a figure and differentiating the mean.

Regenerate the CSVs with PyMuPDF installed using
`python -I data/wall_budget_dns/pipe_pirozzoli2021/make_profiles.py path/to/2103.13383.pdf`.
The arXiv PDF used has SHA-256
`38cc3a8eb5cac80596223c2868011df07991cb70810ea4c678efd393239247a1`.
