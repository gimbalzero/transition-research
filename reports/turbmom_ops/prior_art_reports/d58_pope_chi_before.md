# Prior-art report: Pope's χ as a local factor on the Principle's length (D58)

Stage BEFORE, branch claude/principle-jets-derivation at 08b98460, 2026-12-15. Prior-art agent; stored as returned (summary of
its report, quotes kept).

- **Sign (Pope 1978, read in full).** Eq. 12 (no swirl): χ = ¼(k/ε)³(∂U/∂r − ∂V/∂x)² V/r, signed. Pope adds +C_ε3χ
  to the ε source, so χ > 0 raises ε and lowers the spread. That is how C_ε3 = 0.79 takes the k-ε round jet from
  0.125 to 0.086. Wilcox 2006 instead uses |χ_ω| with f_β = (1 + 85χ_ω)/(1 + 100χ_ω), bounded between 0.85 and 1.
- **The agent's own algebra:**
  - In the round jet V changes sign near 1.55 r½, so χ > 0 in the stress-bearing core.
  - In the thin self-similar round wake V < 0 everywhere, so the signed χ < 0 (it would widen the wake), while
    Wilcox's |χ| would narrow it.
  - With T = 1/|∂U/∂r|, χ reduces to Bradshaw's lateral-divergence ratio ¼(V/r)/|∂U/∂r|.
- **Radial jet** (Yoder, DeBonis & Georgiadis 2013, NASA/TM-2013-218072, Table 2, values from Wilcox):
  - Launder–Sharma k-ε gives round jet 0.120 → 0.086 with Pope's term, but radial jet 0.094 → 0.040, against a
    measured 0.096–0.110 (Rubel's anomaly).
  - Wilcox 2006 gives round 0.094 and radial 0.099.
- **Opposite sign in experiments.** Birch 1997 and Smits, Eaton & Bradshaw 1979 (abstract): lateral divergence
  *increases* the shear stress ("tends to destabilize"), the opposite of Pope's sign.
- **Other reported failures:**
  - Yoder et al.: the term lengthens potential cores and can harm 3-D flows.
  - Thies & Tam 1996 (snippet): Pope's and Sarkar's terms were still inadequate for jets, so they recalibrated all
    the constants.
- **Untested:** the round wake and swirling flows. No published test of χ or f_β was found; Pope excludes swirl.
- **No algebraic or mixing-length use of χ found.** The nearest is Bradshaw's lateral-divergence extra-strain
  correction, whose coefficient was not obtained and whose published sign is opposite.
- **Sources:**
  - Pope 1978, https://tcg.mae.cornell.edu/pubs/Pope_AIAAJ_78.pdf (read in full);
  - Yoder et al. 2013, https://ntrs.nasa.gov/citations/20140002507 (pp. 1–6 and 12–16);
  - the TMR Wilcox page;
  - Smits et al. 1979, doi:10.1017/S0022112079001014 (abstract);
  - Biringen 1978, doi:10.1017/S0022112078001378 (abstract);
  - Rubel 1985, Thies & Tam 1996, Robinson et al. 1995 and Birch 1997 (snippets only).
- **Papers to register (for the coordinator):** Yoder2013 (open NTRS), Robinson1995, Thies1996, Birch1997c,
  Birch1997, Biringen1978; and the Smits1979 DOI.

NOVELTY: stage before; rating N2; confidence medium; depth shallow. Nearest: Pope 1978 with the Bradshaw and Smits et
al. lateral-divergence correction (the same thin-layer ratio). If the item's sign (shorter l where V/r > 0) is held,
it conflicts with the measured destabilising sign in boundary layers.
