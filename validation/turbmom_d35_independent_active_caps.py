"""Apply the committed D35 reduction to independent published DNS budgets."""

from pathlib import Path

import numpy as np

from turbmom_d35_active_length_cap import PTS, caps
from turbmom_midlayer_budget_trends import hoyas_jimenez_cases
from turbmom_wall_budget_dns import BUDGET, DATA, lee_moser_cases, pirozzoli_pipe_cases, schlatter_cases, sillero_cases


MID = slice(3, 6)  # Original D35 stations 0.4, 0.5, 0.6.
NU_KITSIOS = 0.000285714


def thin_cases(cases, stride):
    for name, mean, budget in cases:
        yield name, tuple(q[::stride] for q in mean), tuple(q[::stride] for q in budget)


def el_khoury_cases(stride):
    for label in (180, 360, 550, 1000):
        path = BUDGET / "pipe_el_khoury" / f"pipe_{label}.dat"
        eta, yplus, ur, ut, uz, tau, dudr, rr, tt, zz = np.loadtxt(path)[::stride].T
        k = (ur**2 + ut**2 + uz**2) / 2
        eps = -(rr + tt + zz) / 2
        yield f"El Khoury {label}", (eta, yplus, k, tau, -dudr), (eta, eps)


def kitsios_apg_cases(stride):
    folder = DATA / "apg_kitsios2017"
    for tag, x, ut, d99, *_ in np.loadtxt(folder / "stations.dat", dtype=str):
        ut, d99 = float(ut), float(d99)
        path = folder / f"kitsios2017_{tag}_x{float(x):.1f}.dat"
        y, u, uu, vv, ww, uv = np.loadtxt(path)[::stride].T
        y_budget, signed_eps = np.loadtxt(path.with_suffix(".eps"))[::stride].T
        if not np.allclose(y, y_budget, atol=1e-12, rtol=1e-10):
            raise ValueError(f"APG budget grid differs from {path.name}")
        k = (uu + vv + ww) / (2 * ut**2)
        shear = np.gradient(u, y, edge_order=2) * NU_KITSIOS / ut**2
        eps = -signed_eps * NU_KITSIOS / ut**4
        yield f"Kitsios {tag} x{float(x):.1f}", (y / d99, y * ut / NU_KITSIOS, k, -uv / ut**2, shear), (y_budget / d99, eps)


def evaluate(mean, budget):
    y, _, k, tau, shear = mean
    yb, eps = budget[:2]
    stations = PTS[MID]
    if max(y[0], yb[0]) > stations[0] or min(y[-1], yb[-1]) < stations[-1]:
        raise ValueError("Source grids do not cover the D35 cap stations")
    values = [np.interp(stations, y, q) for q in (k, tau, shear)]
    values.append(np.interp(stations, yb, eps))
    if not np.all(np.asarray(values) > 0):
        raise ValueError("Nonpositive energy, dissipation, shear or momentum flux in the cap window")
    # Farther out, a profile can have zero or negative shear. D35 only scores the mid-layer window.
    with np.errstate(invalid="ignore", divide="ignore"):
        return caps(mean, budget)


def cap_change(native, thin):
    if np.isfinite(native) and np.isfinite(thin):
        return f"{100 * abs(thin / native - 1):.3f}%"
    return "n/a" if np.isinf(native) and np.isinf(thin) else "changed"


def reference_cases(stride):
    names = {"Lee–Moser 1000", "Schlatter–Örlü 3030", "Sillero et al. 6500", "Pirozzoli pipe 1140"}
    cases = [*thin_cases(lee_moser_cases(), stride), *thin_cases(schlatter_cases(), stride),
             *thin_cases(sillero_cases(), stride), *pirozzoli_pipe_cases(stride)]
    return [case for case in cases if case[0] in names]


def main():
    lines = ["Independent DNS active-energy caps using the unchanged D35 reduction",
             "ell = h for channel, R for pipe, delta99 for boundary layer",
             "inf = no finite D35 cap. Percentage is native-to-thinned change in the active mean.",
             "case                              Re_tau   Lc(k)/ell Lc(ka)/ell   ka/k   active points (0.4, 0.5, 0.6)      change"]
    channels = sorted(hoyas_jimenez_cases(), key=lambda case: int(case[0].split()[-1]))
    groups = (
        (thin_cases(channels, 1), thin_cases(channels, 2)),
        (el_khoury_cases(1), el_khoury_cases(2)),
        (kitsios_apg_cases(1), kitsios_apg_cases(2)),
        (reference_cases(1), reference_cases(2)),
    )
    scored = {}
    for native, thinned in groups:
        scored.update(evaluate_pair(full, thin) for full, thin in zip(native, thinned, strict=True))

    for name, (retau, full, thin) in scored.items():
        values = " ".join(f"{v:6.3f}" for v in full["ka_prof"][MID])
        delta = cap_change(full["ka"], thin["ka"])
        lines.append(f"{name:32s} {retau:7.1f} {full['k']:10.3f} {full['ka']:10.3f} {full['ka/k']:7.3f} {values:>29s} {delta:>11s}")

    lines.append("\nActive cap ratios using each case's own outer unit")
    for numerator, denominator in (
        ("Hoyas–Jiménez 950", "Lee–Moser 1000"),
        ("Hoyas–Jiménez 950", "Schlatter–Örlü 3030"),
        ("Hoyas–Jiménez 2000", "Sillero et al. 6500"),
        ("Hoyas–Jiménez 950", "El Khoury 1000"),
        ("Lee–Moser 1000", "El Khoury 1000"),
        ("El Khoury 1000", "Pirozzoli pipe 1140"),
    ):
        ratio = scored[numerator][1]["ka"] / scored[denominator][1]["ka"]
        ratio_thin = scored[numerator][2]["ka"] / scored[denominator][2]["ka"]
        lines.append(f"{numerator} / {denominator}: {ratio:.3f} (thinning change {cap_change(ratio, ratio_thin)})")

    lines.append("\nD35 cap trends per e-fold in Re_tau (Re_tau > 450)")
    for label in ("Hoyas–Jiménez", "El Khoury"):
        series = [(rt, full, thin) for name, (rt, full, thin) in scored.items()
                  if name.startswith(label) and rt > 450]
        x = np.log([rt for rt, _, _ in series])
        for tag in ("k", "ka"):
            slope = np.polyfit(x, [full[tag] for _, full, _ in series], 1)[0]
            slope_thin = np.polyfit(x, [thin[tag] for _, _, thin in series], 1)[0]
            lines.append(f"{label} {tag} ({len(x)} cases): {slope:+.4f} (two-grid {slope_thin:+.4f})")

    output = "\n".join(lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


def evaluate_pair(native, thin):
    name, mean, budget = native
    if name != thin[0]:
        raise ValueError(f"Native and thinned cases differ for {name}")
    retau, full = evaluate(mean, budget)
    _, reduced = evaluate(*thin[1:])
    return name, (retau, full, reduced)


if __name__ == "__main__":
    main()
