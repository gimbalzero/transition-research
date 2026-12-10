"""A priori streamwise-strain screen on the D16 data and additional mixing layers."""

from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import turbmom_d16_alignment_audit as audit
import turbmom_r66_vprime as r66


DATA = Path(__file__).resolve().parents[1] / "data"
R85 = DATA / "free_shear_r85"
CASE_NAMES = ("unforced", "weakly forced", "strongly forced")


def sample_curves(curves, n):
    """Return aligned interpolation samples, excluding extrapolation."""
    x = np.unique(np.concatenate([curve[:, 0] for curve in curves]))
    low = max(curve[:, 0].min() for curve in curves)
    high = min(curve[:, 0].max() for curve in curves)
    x = np.union1d(np.linspace(low, high, n), x[(x >= low) & (x <= high)])
    return [np.interp(x, *curve.T) for curve in curves]


def stress_ratio(tau, k):
    i = np.argmax(np.abs(tau))
    return abs(tau[i]) / k[i]


def jet_share(eta, tau, k, uu_minus_vv, spreading, decay):
    """Use the D17a mean similarity shapes with measured stress and energy."""
    if decay == 0.5:
        c = np.arccosh(np.sqrt(2))
        f = 1 / np.cosh(c * eta) ** 2
        df = -2 * c * f * np.tanh(c * eta)
        weight = np.ones_like(eta)
    else:
        c = np.sqrt(2) - 1
        f = (1 + c * eta**2) ** -2
        df = -4 * c * eta * (1 + c * eta**2) ** -3
        weight = eta
    normal = -spreading * (decay * f + eta * df) * uu_minus_vv
    shear = -np.abs(tau) * df
    i = np.argmax(np.abs(tau))
    bulk = np.trapezoid(weight * normal, eta) / np.trapezoid(weight * shear, eta)
    return abs(tau[i]) / k[i], normal[i] / shear[i], bulk


def jets(n):
    x, _, _, tau, k, vv = r66.plane_jet(n)
    source = DATA / "free_shear_agard" / "SHL31_planejet.dat"
    text = source.read_text().split("# eta\ty/y_m/2\tu'\n", 1)[1].split("# eta", 1)[0]
    u = np.array([list(map(float, line.split())) for line in text.splitlines()
                  if line.strip() and not line.startswith("#")])
    uu = np.interp(x, u[:, 1], u[:, 2]) ** 2
    plane = jet_share(x, tau, k, uu - vv, 0.100, 0.5)

    data = np.genfromtxt(DATA / "round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
    radius = np.linspace(0, data["eta"][-1], n)
    tau, k, uu, vv = [np.interp(radius, data["eta"], data[column]) for column in
                     ("uv_Uc2", "k_Uc2", "uu_Uc2", "vv_Uc2")]
    round_flow = jet_share(radius / 0.094, tau, k, uu - vv, 0.094, 1.0)
    return plane, round_flow


def temporal_mixing(case):
    rows = []
    for path in sorted((R85 / "rogers_moser1994_shl05" / case).glob("uvw.*")):
        time = None
        profile = []
        for line in path.read_text().splitlines():
            if "time =" in line:
                time = float(line.split("time =", 1)[1].split(",", 1)[0])
            fields = line.split()
            if len(fields) == 10:
                try:
                    profile.append([float(cell) for cell in fields])
                except ValueError:
                    continue
        if time is not None and time >= 100 and profile:
            data = np.array(profile)
            rows.append(stress_ratio(data[:, 6], 0.5 * data[:, 3:6].sum(axis=1)))
    return np.array(rows)


def spatial_mixing(n):
    folder = R85 / "oster1982_shl03"
    def get(curve_number):
        return np.loadtxt(folder / f"c{curve_number}.dat")

    ratios = []
    for vi in range(157, 162):
        for wi in (162, 163):
            for ti in (164, 165):
                u, v, w, tau = sample_curves([get(i) for i in (31, vi, wi, ti)], n)
                ratios.append(stress_ratio(tau, 0.5 * (u**2 + v**2 + w**2)))
    yield "Oster–Wygnanski (hot wire; curve and station envelope)", min(ratios), max(ratios)

    data = np.loadtxt(R85 / "delville_shl04/kuv.800")
    ratios = [stress_ratio(data[:, j + 2], data[:, j + 1]) for j in (0, 3, 6)]
    yield "Delville (hot wire; station range)", min(ratios), max(ratios)

    folder = R85 / "wygnanski_fiedler1970_shl00"
    ratios = []
    for i in range(3):
        u, v, w, tau = sample_curves([np.loadtxt(folder / f"c{j+i}.dat")
                                       for j in (62, 65, 68, 71)], n)
        ratios.append(stress_ratio(tau / 100, 0.5 * (u**2 + v**2 + w**2)))
    yield "Wygnanski–Fiedler (hot wire; uv units inferred)", min(ratios), max(ratios)

    for i in range(1, 6):
        data = []
        for line in (DATA / f"mixing_layer_mehta1991/SHL02_C{i:02}.dat").read_text().splitlines():
            fields = line.split()
            if len(fields) == 9:
                try:
                    data.append([float(value) for value in fields])
                except ValueError:
                    continue
        if data:
            a = np.array(data)
            limit = stress_ratio(a[:, 5], 0.5 * (a[:, 3] + a[:, 4]))
            yield f"Mehta r={0.4 + 0.1*i:.1f} (hot wire; strongest recorded point, w² missing)", 0.0, limit


def table(n):
    plane, round_flow = jets(n)
    jet_data, wake_data = audit.evaluate(n)
    eligible = {
        "G&W spatial plane jet (hot wire)": plane,
        "HCG spatial round jet (LDA)": round_flow,
        **{name + " (DNS)": (jet_data[name][1], 0.0, 0.0) for name in
           ("vRH plane jet (temporal)", "Cimarelli plane jet (temporal)")},
        **{case + " (DNS)": (row[0], 0.0, 0.0) for case, row in wake_data.items() if "MRE" in case},
    }
    for i, name in enumerate(CASE_NAMES, 1):
        values = temporal_mixing(f"case{i}")
        eligible[f"Rogers–Moser temporal mixing {name} (DNS)"] = (np.median(values), 0.0, 0.0)
    return eligible


def main():
    coarse = table(1601)
    fine = table(3201)
    change = max(abs(a-b) / abs(b) for name in fine for a, b in zip(coarse[name], fine[name]) if b)
    lines = ["Eligible: stress/k | pointwise normal/shear production | ratio of integrated terms"]
    lines += [f"  {name}: {a:.4f}  {point:+.4f}  {bulk:+.4f}" for name, (a, point, bulk) in fine.items()]
    values = np.array(list(fine.values()))
    for column, label in ((1, "Pointwise"), (2, "Integrated")):
        a, x = values[:, 0], values[:, column]
        reversals = sum(x[j] > x[i] and a[j] > a[i] for i in range(len(x)) for j in range(len(x)))
        rho = spearmanr(x, a).statistic
        lines.append(f"{label}: Spearman rho {rho:+.3f}; increasing pairs with distinct strain shares {reversals}")
    lines.append(f"Max relative interpolation change on eligible rows: {change:.2%}")
    lines.append("Spatial mixing layers: available stress/k; strain share unavailable without centreline drift")
    for (name, low, high), (_, previous_low, previous_high) in zip(spatial_mixing(3201), spatial_mixing(1601)):
        error = max(abs(low - previous_low), abs(high - previous_high))
        lines.append(f"  {name}: [{low:.4f}, {high:.4f}], grid delta {error:.5f}")
    lines.append("Reading/station scatter on eligible DNS:")
    _, wakes = audit.evaluate(3201)
    for name, (_, lo, hi) in wakes.items():
        lines.append(f"  {name}: [{lo:.3f}, {hi:.3f}]; spatial wake outside rank test")
    for i, name in enumerate(CASE_NAMES, 1):
        values = temporal_mixing(f"case{i}")
        lines.append(f"  Rogers–Moser {name}: [{values.min():.3f}, {values.max():.3f}] over t >= 100")
    output = "\n".join(lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


if __name__ == "__main__":
    main()
