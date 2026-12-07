# Validation datasets

Every experimental or DNS number the code is validated against lives here, one JSON file
per dataset, with its source. Load them with `hyptran.data` (`data.load(name)`,
`data.select(ds, quantity, **conditions)`, `data.to_si(record)`). `tests/test_data.py`
checks that every file parses and that every record has a source, a provenance label and units.

| File | What | Sources |
|---|---|---|
| `tunnel9_mach10_cone.json` | AEDC Tunnel 9, Mach 10, 7-deg cone, N2: five runs, onset, N factors, receptivity coefficients, predicted onset | Marineau et al. AIAA 2014-3108; Balakumar & Chou, AIAA J 56(1) 2018 |
| `schuabb2025_hwt8_dns.json` | Sandia HWT-8, Mach 8: conditions, Fig. 4 N factors, DNS amplitudes and onset | Schuabb et al., JFM 1017 A33 (2025) |
| `hwt8_nozzle_noise_dns.json` | HWT-8 empty-nozzle pressure spectrum and planar forcing amplitude | Schuabb et al., Sec. 2.3 and Appendix A |
| `hwt8_onset.json` | HWT-8 measured onset vs unit Reynolds number, with the Pate correlation | Schuabb et al. Fig. 15 (data of Casper et al. 2016) |
| `larc20_mach6_cone.json` | NASA LaRC 20-Inch Mach 6, 7-deg cone: onset | Leidy et al. AIAA 2021-0149; Rufer & Berridge AIAA 2011-3877 |
| `larc20_nozzle_noise_dns.json` | LaRC 20-Inch Mach 6 nozzle DNS: freestream noise statistics | Hildebrand, Choudhari & Duan AIAA 2022-3776 (slides) |

## Schema (`schema_version` 1)

Top level: `id` (equals the file stem), `title`, `facility`, `gas`, `model`, `description`,
`definitions` (for example how transition onset is defined), `sources` and `records`.

`sources` maps a short key to `citation`, `doi` and `url` (an open copy where one exists).
A source with neither DOI nor URL must carry a `note` saying why.

Each record:

| Field | Meaning |
|---|---|
| `id` | Unique within the file. |
| `quantity` | What is measured, in snake_case (e.g. `transition_onset_x`, `peak_n_factor`). |
| `value` | A number, or `null` when only a range is known. |
| `range` | Optional `[lo, hi]`. A `null` end is open: `[null, 222]` means "below 222". For onset, the bracketing sensor stations or a plotted error bar. |
| `units` | As reported by the source, from the list in `hyptran.data.UNITS` (`1` is dimensionless; `1e6/m` is unit Reynolds number in millions per metre; `unstated` means the source gives none, and needs a `note`). |
| `uncertainty` | The measurement uncertainty stated by the source (plus or minus, same units), or `null` if none is stated. |
| `provenance` | `DIRECT` or `DIGITIZABLE` (below). |
| `readoff_uncertainty` | DIGITIZABLE only: our read-off uncertainty (plus or minus, same units), or `null` if it was not quantified. |
| `source`, `locator` | Source key, and the table, figure, equation, section or page. |
| `conditions` | Optional case labels used for lookup (run number, frequency, nose radius, unit Reynolds number). Keys carry their units, e.g. `f_kHz`. |
| `verified`, `verified_note` | `true` only if the value was re-checked against an open copy of the source when this file was written; the note says how. |
| `note` | Caveats: normalisation, approximations, conflicts between sources. |

## Provenance labels

- **DIRECT**: the number is tabulated or stated in the text of the source. Words like
  "about" or "near" in the source are kept in `note`.
- **DIGITIZABLE**: the number was read off a plot. It carries a read-off uncertainty
  on top of any measurement uncertainty, and should be re-digitised before it is used for a
  close pass/fail call.

Values marked `verified: false` come from our audits of the primary sources and were not
re-checked against an open copy when the file was written (for example, Schuabb Table 1 is an
image in the journal HTML, and the Leidy and Hildebrand PDFs do not yield text cheaply). They
are not known to be wrong.

## Caveats worth knowing

- Tunnel 9: Marineau and Balakumar & Chou give different unit Reynolds numbers and
  freestream temperatures for the same runs; both are kept. The Balakumar & Chou onset threshold
  (0.1 or 0.2) was chosen using these same sharp-cone runs, so their predicted onsets are not
  held-out predictions. Their freestream spectrum fit is from pitot data with unstated units.
- Schuabb: Table 1 "post-shock" values are just behind the shock, not at the cone surface.
  DNS amplitudes are normalised by that pressure (1010.02 Pa).
- LaRC 20-Inch: the cone onset data (Leidy, Rufer) and the nozzle-noise DNS come from
  different tunnel entries.
