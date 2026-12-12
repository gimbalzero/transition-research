"""cleanslate T6b (row A15 reading of T6), frozen in amendment 13. SEMI-BLIND: the coordinator reported the maximum
digitised difference (1.8% of the peak deficit) before this freeze. Screen-grade.

Premise tested: the unforced and weakly forced Moser-Rogers-Ewing wakes have the same mean deficit shape, within the
amendment-4 tolerance (2%), so that T6's normal-stress difference is a mean-equal, stress-different pair.
Data: data/plane_wake_moser1998/fig4_mean_deficit.csv (dU/U0 against y/b; per-point reading uncertainty).
Statistic: at every weakly forced station, |dU/U0(wf) - dU/U0(unf)| with unforced linearly interpolated in y/b
(common range only); M = max over stations, in units of the peak deficit (|dU/U0| at the centre ~ 1).
Pass (same mean shape): M <= 0.02. Fail: M >= 0.05. Between: partial. Also reported: the combined reading uncertainty
at the worst station and the excluded y/b gap stated in the README (0.75-1.20 for the dashed line).
Resolution: every other unforced point; M changing by more than 0.005 absolute -> inconclusive.
"""
import csv
import os
import numpy as np
import cs_data as cd


def load():
    d = {}
    with open(os.path.join(cd.D, "plane_wake_moser1998", "fig4_mean_deficit.csv")) as fh:
        for r in csv.DictReader(fh):
            d.setdefault(r["case"], []).append((float(r["y_over_b"]), float(r["dU_over_U0"]), float(r["readoff_unc_over_U0"])))
    return {k: np.array(sorted(v)) for k, v in d.items()}


def M(unf, wf):
    lo, hi = unf[0, 0], unf[-1, 0]
    s = wf[(wf[:, 0] >= lo) & (wf[:, 0] <= hi)]
    diff = np.abs(s[:, 1] - np.interp(s[:, 0], unf[:, 0], unf[:, 1]))
    i = int(np.argmax(diff))
    unc = np.hypot(s[i, 2], np.interp(s[i, 0], unf[:, 0], unf[:, 2]))
    return float(diff[i]), float(s[i, 0]), float(unc), len(s), float(np.sqrt(np.mean(diff ** 2)))


def main():
    print(cd.header())
    print("# T6b: same mean deficit shape for the MRE unforced / weakly forced pair? (A15 reading of T6); semi-blind")
    d = load()
    unf, wf = d["unforced"], d["weakly_forced"]
    peak = abs(unf[0, 1])
    m, y, unc, n, rms = M(unf, wf)
    mt = M(unf[::2], wf)[0]
    print(f"stations compared {n}; y/b range of weakly forced {wf[0,0]:.2f}-{wf[-1,0]:.2f}; peak |dU/U0| (unforced) {peak:.4f}")
    print(f"M = {m/peak:.4f} of peak at y/b = {y:.2f} (combined reading uncertainty {unc:.4f}); rms {rms/peak:.4f}; "
          f"thinned M = {mt/peak:.4f}")
    if abs(mt - m) / peak > 0.005:
        v = "INCONCLUSIVE (resolution)"
    else:
        v = "PASS" if m / peak <= 0.02 else ("FAIL" if m / peak >= 0.05 else "PARTIAL")
    print(f"VERDICT T6b (screen-grade, semi-blind): {v}")


if __name__ == "__main__":
    main()
