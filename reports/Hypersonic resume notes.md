# Hypersonic work: where it stands and how to resume (paused 2026-12-08)

The hypersonic program is paused in favour of the turbulence program. This note is the entry point for coming back to it.

## State in one paragraph

**HWT-8 (single tunnel, works).** Onset is predicted to 0.3–1.2 sensor stations RMS from tunnel noise, with no fit to the case predicted. The chain is:
1. Receptivity from the 0.05 mm nose, computed by Navier–Stokes mean flow plus shock-fitted HLNS.
2. Oblique slow waves at ψ = 70°.
3. PSE growth.
4. Amplitude criterion.

The spread in the result reflects the unknown spread of noise directions.

**LaRC 20-inch (held-out, fails).** The same chain, with ψ = 58° and receptivity from the 0.152 mm nose (C = 0.265, ratio to planar 0.116, converged), predicts no onset within the cone. Matching the data needs 70–1300× more noise variance. Planar receptivity lands near the Leidy onset. The details are in `reports/Oblique noise receptivity plan.md`, section "LaRC 20-inch held-out onset".

## Open questions, in order

1. **LaRC noise composition and direction.** Slow, fast or entropy waves, and over what angles? This needs Hildebrand et al. (2020) and Deegan et al. (2018) nozzle DNS details, Chou et al. (2018), and any LaRC hot-wire or focusing-schlieren spectra.
2. **High-frequency LaRC spectrum.** Is the pitot under-read by 10× or more at 250–400 kHz?
3. **Direction spread on HWT-8.** The Schuabb 3-D noise spectrum would pin the σ that sets the 0.3 to 1.2 range.
4. **Onset criterion transfer.** Is the LaRC breakdown at the same second-mode amplitude?

## How to rerun

- **LaRC prediction:** `LARC_PROCS=3 python validation/larc20_onset_prediction.py`. It reads the nose cache `validation/nose_hlns_oblique_Rn0.152_larc20_f325.json`. Use `--receptivity=sharp` for the tip HLNS and `--fill` to retry failed PSE rows.
- **Nose HLNS:**
  - HWT-8: `python validation/nose_hlns.py oblique <Rn> <psi> <fkHz>`.
  - LaRC: the same command with `NOSE_HLNS_TUNNEL=larc20`.
  - Run long jobs detached with `setsid nohup`, at most 3 processes (memory).
- **HWT-8 onset:** `python validation/hwt8_onset_prediction.py` (sources nose0.05, nose0.05_spread4, nose0.05_spread8).
- **Figures:** `python validation/paper_figures.py`. It reads caches only.

## Known caveats

- PSE at 150 kHz fails on the LaRC cone ("mode is damped at x_seed").
- At Rn = 0.05 mm the shock is thick, and it is treated as a sharp jump.
- U∞ for LaRC is inconsistent between sources by 3% (949 against 923 m/s).
