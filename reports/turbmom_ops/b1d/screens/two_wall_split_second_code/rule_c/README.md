# Second code for rule C (split by position when both walls pull the same way)

Lena, 2026-12-23, own code, [limits](limits.md) first; rule and first results: [two_wall_split_position.md](../../../two_wall_split_position.md). Outputs are Clara's rerun and agree with Lena's report. Two paths in `c.py` were made relative after the run: start it from the repository root. `s2.py` ends with the row guard stopping a case; `s2b.py` repeats that case elsewhere.

| Case | Rule C | Version 1 |
|---|---|---|
| what broke form B: Couette flow at round-off, body force with nearly equal walls, moving-wall annulus | holds, smooth, one solution | the same |
| a wall stress through zero, stress monotonic: plane gap, annulus, curved channel | **jump at most 3 x 10⁻⁹,** no folds | jumps by 0.5 to 18% |
| the same, with a zone of reversed stress (body force) | jumps too, 0.2 to 35%: smaller than version 1 for a weak force, **larger for a strong one** | jumps 3 to 21% |
| same-sign walls with a strongly reversed zone | **folds** (several solutions) | none |
| both wall stresses near zero, body force | **velocity difference moves by 39% with the ratio of two tiny stresses** | within 0.4% |
| coarse grid (100 cells) with a reversed zone | error up to 0.7% | 0.1 to 0.3% |

**Reading:** better than version 1 wherever the stress is monotonic, sometimes worse where a body force makes it turn. **Count:** about 46 formula x flow. **Guard:** every solve entered it first; seven cases stopped (0.4 to 1.7% from a row), none of them printed.
