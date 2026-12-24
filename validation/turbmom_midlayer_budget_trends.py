"""Measure Reynolds-number trends from the committed full k budgets."""

from pathlib import Path

import numpy as np

from turbmom_wall_budget_dns import DATA, friction_reynolds, lee_moser_cases, schlatter_cases, sillero_cases


STATIONS = np.array([0.30, 0.40, 0.50, 0.60, 0.70])
BUDGET_LABELS = ("k+", "eps_outer", "P_outer", "transport_outer")
LENGTH_LABELS = ("1.5*dln(k+)", "-dln(eps_outer)", "dln(Lambda/ell)")


def hoyas_jimenez_cases():
    folder = DATA / "channel_dns"
    for path in sorted(folder / f"hoyas_jimenez_{case}.bal.kbal" for case in ("Re550", "Re950", "Re2000")):  # the reported set
        name = path.name.removesuffix(".bal.kbal")
        profile = np.loadtxt(folder / f"{name}.prof", comments="%")
        budget = np.loadtxt(path, comments="%")
        eta, yplus = profile[:, :2].T
        k = 0.5 * np.sum(profile[:, 3:6]**2, axis=1)
        terms = (budget[:, 0], -budget[:, 2], budget[:, 3], budget[:, 1], budget[:, 5] + budget[:, 6])
        mean = (eta, yplus, k, -profile[:, 10], profile[:, 6])
        yield f"Hoyas–Jiménez {name.split('Re')[1]}", mean, terms


def sample_case(mean, budget, stride):
    y, _, k = mean[:3]
    yb, eps, production, yb_plus, transport = budget
    outer = friction_reynolds(yb, yb_plus)
    y, yb = y[::stride], yb[::stride]
    if min(y[-1], yb[-1]) < STATIONS[-1] or max(y[0], yb[0]) > STATIONS[0]:
        raise ValueError("Extrapolation would be needed at a requested station")
    k = np.interp(STATIONS, y, k[::stride])
    rates = [outer * np.interp(STATIONS, yb, q[::stride]) for q in (eps, production, transport)]
    if np.any(k <= 0) or np.any(rates[0] <= 0):
        raise ValueError("Nonpositive k or dissipation at a requested station")
    return np.column_stack((k, *rates))


def trend(retau, values):
    log_re = np.log(retau)
    centered = log_re - log_re.mean()
    return np.tensordot(centered, values, axes=(0, 0)) / (centered @ centered)


def length_trend(retau, values):
    slopes = trend(retau, np.log(values[:, :, :2]))
    energy = 1.5 * slopes[:, 0]
    dissipation = -slopes[:, 1]
    return np.column_stack((energy, dissipation, energy + dissipation))


def table_rows(labels, native, thin, *, signed=False):
    # A zero agrees only when it remains zero after thinning.
    flags = np.abs(native - thin) > 0.02 * np.abs(native)
    spec = "+.5f" if signed else ".5f"
    for label, values, unstable in zip(labels, native.T, flags.T, strict=True):
        cells = (f"{v:{spec}}{'*' if flag else ' ':1s}" for v, flag in zip(values, unstable, strict=True))
        yield f"{label:18s}" + " ".join(f"{cell:>11s}" for cell in cells)


def main():
    lines = ["Full DNS kinetic-energy budgets in outer units",
             "ell = delta99 (ZPG) or h (channel); transport > 0 denotes import",
             "* flags >2% change under native-grid thinning",
             f"{'y/ell':18s}" + " ".join(f"{y:10.2f} " for y in STATIONS)]
    groups = {
        "ZPG boundary layer": [*schlatter_cases(include_transport=True), *sillero_cases(include_transport=True)],
        "Plane channel": [*hoyas_jimenez_cases(), *lee_moser_cases(include_transport=True)],
    }
    for family, cases in groups.items():
        records = sorted((friction_reynolds(*mean[:2]), name, mean, terms) for name, mean, terms in cases)
        fit_re, fit_native, fit_thin = [], [], []
        lines.append(f"\n{family}")
        for retau, name, mean, budget in records:
            if abs(friction_reynolds(budget[0], budget[3]) / retau - 1) > 0.002:
                raise ValueError(f"Mean and budget wall scaling differ for {name}")
            native = sample_case(mean, budget, 1)
            thin = sample_case(mean, budget, 2)
            lines.append(f"\n{name}: Re_tau {retau:.2f}")
            lines.extend(table_rows(BUDGET_LABELS, native, thin))
            if retau > 450:
                fit_re.append(retau)
                fit_native.append(native)
                fit_thin.append(thin)

        native, thin = np.asarray(fit_native), np.asarray(fit_thin)
        lines.append(f"\n{family} trends per e-fold in Re_tau ({len(fit_re)} cases above 450)")
        for labels, fit in ((BUDGET_LABELS, trend), (LENGTH_LABELS, length_trend)):
            lines.extend(table_rows(labels, fit(fit_re, native), fit(fit_re, thin), signed=True))

    output = "\n".join(line.rstrip() for line in lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


if __name__ == "__main__":
    main()
