"""Compare true DNS kinetic-energy dissipation with D7, D23 and D27."""

import io
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BUDGET = DATA / "wall_budget_dns"
C = 0.1374
CD = 0.8371
A = 1.43
POINTS = np.array([0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90])


def friction_reynolds(eta, yplus):
    valid = (eta >= 0.05) & (eta <= 0.9)
    return float(np.median(yplus[valid] / eta[valid]))


def schlatter_cases(*, include_transport=False):
    for budget_path in sorted((BUDGET / "zpg").glob("bud_*_dns_k.prof")):
        label = budget_path.name.split("_")[1]
        profile = np.loadtxt(DATA / "bl_dns" / f"vel_{label}_dns.prof", comments="%")
        _, table = budget_path.read_text().split("Wall-normal profiles:", 1)
        budget = np.loadtxt(io.StringIO(table.strip().split("\n", 1)[1]))
        if not np.allclose(profile[:, :2], budget[:, :2], rtol=2e-6, atol=1e-7):
            raise ValueError(f"Mean and budget wall units differ for {label}")
        eta, yplus = profile[:, :2].T
        variance = (profile[:, 3:6] ** 2).sum(axis=1)
        mean = (eta, yplus, variance / 2, -profile[:, 6], profile[:, 12])
        terms = (budget[:, 0], -budget[:, 4], budget[:, 3])
        if include_transport:
            terms += (budget[:, 1], budget[:, 5] + budget[:, 6])
        yield f"Schlatter–Örlü {label}", mean, terms


def sillero_cases(*, include_transport=False):
    folder = BUDGET / "zpg_sillero"
    for profile_path in sorted(folder.glob("*.prof")):
        profile = np.loadtxt(profile_path, comments="%")
        components = [np.loadtxt(profile_path.with_suffix(f".bal.{field}"), comments="%")
                      for field in ("uu", "vv", "ww")]
        reference = components[0]
        if any(not np.array_equal(reference[:, :2], table[:, :2]) for table in components[1:]):
            raise ValueError(f"Stress-budget component grids differ for {profile_path.name}")
        mean_retau = friction_reynolds(*profile[:, :2].T)
        budget_retau = friction_reynolds(*reference[:, :2].T)
        if abs(mean_retau / budget_retau - 1) > 0.002:
            raise ValueError(f"Profile and budget wall scales differ for {profile_path.name}")
        variance = (profile[:, 2:5] ** 2).sum(axis=1)
        mean = (profile[:, 0], profile[:, 1], variance / 2, -profile[:, 5], profile[:, 17])
        eps = -0.5 * sum(table[:, 6] for table in components)
        prod = 0.5 * sum(table[:, 2] for table in components)
        terms = (reference[:, 0], eps, prod)
        if include_transport:
            transport = 0.5 * sum(table[:, 4] + table[:, 5] for table in components)
            terms += (reference[:, 1], transport)
        yield f"Sillero et al. {profile_path.stem.split('.')[-1]}", mean, terms


def lee_moser_cases(*, include_transport=False):
    folder = BUDGET / "channel_lee_moser"
    for label in (1000, 5200):
        prefix = f"LM_Channel_{label}"
        profile = np.loadtxt(folder / f"{prefix}_mean_prof.dat", comments="%")
        stress = np.loadtxt(folder / f"{prefix}_vel_fluc_prof.dat", comments="%")
        budget = np.loadtxt(folder / f"{prefix}_RSTE_k_prof.dat", comments="%")
        if any(not np.array_equal(profile[:, :2], table[:, :2]) for table in (stress, budget)):
            raise ValueError(f"Mean, stress and budget wall units differ for {prefix}")
        eta, yplus = profile[:, :2].T
        mean = (eta, yplus, stress[:, 8], -stress[:, 5], profile[:, 3])
        terms = (eta, budget[:, 7], budget[:, 2])
        if include_transport:
            terms += (budget[:, 1], budget[:, 3] + budget[:, 6])
        yield f"Lee–Moser {label}", mean, terms


def pirozzoli_couette_cases(stride):
    for label in (171, 260, 507, 986):
        profile = np.loadtxt(DATA / "couette_dns" / f"coue{label}.dat", skiprows=18)[::stride]
        eta, yplus, u, urms, vrms, wrms, uv = np.vstack((np.zeros(7), profile)).T
        shear = np.gradient(u, yplus, edge_order=2)
        shear[0] = 1.0
        production = -uv * shear
        variance_curvature = np.gradient(np.gradient(vrms**2, yplus, edge_order=2), yplus, edge_order=2)
        k = (urms**2 + vrms**2 + wrms**2) / 2

        path = BUDGET / "couette_pirozzoli" / f"excess_{label}.csv"
        budget_yplus, excess = np.loadtxt(path, delimiter=",", skiprows=1)[::stride].T
        inside = budget_yplus <= yplus[-1]
        budget_yplus, excess = budget_yplus[inside], excess[inside]
        budget_production = np.interp(budget_yplus, yplus, production)
        eps = budget_production - excess / budget_yplus
        eps -= np.interp(budget_yplus, yplus, variance_curvature)
        budget_eta = budget_yplus / friction_reynolds(eta, yplus)
        yield f"Pirozzoli Couette {label}", (eta, yplus, k, -uv, shear), (budget_eta, eps, budget_production)


def pirozzoli_pipe_cases(stride):
    folder = BUDGET / "pipe_pirozzoli2021"
    cases = ((180, 180.3), (500, 495.3), (1140, 1136.6),
             (2000, 1976.0), (3000, 3028.1), (6000, 6019.4))
    for label, retau in cases:
        profile = np.loadtxt(folder / f"Pipe_profiles_Retau{label}.dat", comments="%")[::stride]
        yplus, u, _, uu, vv, ww, tau, _ = np.vstack((np.zeros(8), profile)).T
        eta = yplus / retau
        shear = np.gradient(u, yplus, edge_order=2)
        shear[0] = 1.0
        production = tau * shear
        k = (uu + vv + ww) / 2
        k_gradient = np.gradient(k, yplus, edge_order=2)
        diffusion = np.gradient(k_gradient, yplus, edge_order=2) - k_gradient / (retau - yplus)

        budget_eta, excess = np.loadtxt(folder / f"ratio_{label}.csv", delimiter=",", skiprows=1)[::stride].T
        if np.any(excess <= -1) or budget_eta[-1] > eta[-1]:
            raise ValueError(f"Unusable pipe budget ratios or grid for {label}")
        budget_production = np.interp(budget_eta, eta, production)
        eps = budget_production / (1 + excess) + np.interp(budget_eta, eta, diffusion)
        yield f"Pirozzoli pipe {label}", (eta, yplus, k, tau, shear), (budget_eta, eps, budget_production)


def reduce_case(mean, budget, stride, *, radial=False):
    eta, yplus, k, tau, shear = (column[::stride] for column in mean)
    eta_budget, eps, production = (column[::stride] for column in budget)
    retau = friction_reynolds(eta, yplus)
    area_weight = 1 - eta if radial else 1
    width = np.trapezoid((tau + shear) * area_weight, yplus) / (tau[0] + shear[0])
    if POINTS[0] < max(eta[0], eta_budget[0]) or POINTS[-1] > min(eta[-1], eta_budget[-1]):
        raise ValueError("Extrapolation would be needed at a requested point")
    k, tau, shear = [np.interp(POINTS, eta, quantity) for quantity in (k, tau, shear)]
    eps = np.interp(POINTS, eta_budget, eps)
    pbudget = np.interp(POINTS, eta_budget, production)
    if np.any(k <= 0) or np.any(eps <= 0) or np.any(shear <= 0):
        raise ValueError("Undefined length at requested sample")
    y = POINTS * retau
    length = CD * k**1.5 / eps
    transport = tau / (C * shear * np.sqrt(k))
    b = transport / length
    relation = 0.5 * np.cbrt(2 * A * y / length)
    d7 = 2 / np.sqrt((A * y)**-2 + width**-2)
    d23 = 1 / np.sqrt((2 * A * y)**-2 + width**-2)
    d31 = tau**2 / (np.sqrt(k) * width * eps)
    return {
        "Re_tau": retau,
        "W/delta": width / retau,
        "P_shear/eps": tau * shear / eps,
        "P_budget/eps": pbudget / eps,
        "Lambda/delta": length / retau,
        "Lambda/y": length / y,
        "L_nu/delta": transport / retau,
        "B": b,
        "D27 B": relation,
        "B/D27": b / relation,
        "D7 Lambda/delta": d7 / retau,
        "D23 Lambda/delta": d23 / retau,
        "D31 diagnostic": d31,
    }


def case_lines(name, fine, change, thickness):
    yield f"\n{name}: Re_tau {fine['Re_tau']:.1f}; W/{thickness} {fine['W/delta']:.3f}"
    for label, values in fine.items():
        if isinstance(values, np.ndarray):
            if thickness != "delta99":
                label = label.replace("/delta", f"/{thickness}")
            yield f"{label:19s}" + " ".join(f"{v:6.3f}" for v in values)
    yield f"{'thinning change %':19s}" + " ".join(f"{100*v:6.2f}" for v in change)
    yield f"{'<=2% change':19s}" + " ".join(f"{'yes' if v <= 0.02 else 'no':>6s}" for v in change)


def main():
    lines = ["Published ZPG DNS dissipation; comparisons fixed before reduction",
             "Sillero budgets use minus half the sum of the three normal-stress dissipation terms.",
             "y/delta99          " + " ".join(f"{x:6.2f}" for x in POINTS)]
    stable_values = []
    high_re_profiles = []
    for name, mean, budget in [*schlatter_cases(), *sillero_cases()]:
        fine = reduce_case(mean, budget, 1)
        coarse = reduce_case(mean, budget, 2)
        change = np.abs(coarse["B/D27"] / fine["B/D27"] - 1)
        resolved = change <= 0.02
        stable_values.extend(fine["B/D27"][resolved])
        if fine["Re_tau"] >= 1200:
            high_re_profiles.append(fine["B/D27"])
        lines.extend(case_lines(name, fine, change, "delta99"))
    lines.append(f"\nResolved B/D27 range: {min(stable_values):.3f} to {max(stable_values):.3f} "
                 f"({len(stable_values)} rows)")
    high_re = np.array(high_re_profiles)
    for i, eta in enumerate(POINTS):
        lines.append(f"Re_tau >= 1200, y/delta99 {eta:.2f}: B/D27 "
                     f"{high_re[:, i].min():.3f} to {high_re[:, i].max():.3f}")
    lines.append("\nPublished plane-channel DNS dissipation (Lee–Moser)")
    lines.append("y/h                " + " ".join(f"{x:6.2f}" for x in POINTS))
    for name, mean, budget in lee_moser_cases():
        fine = reduce_case(mean, budget, 1)
        coarse = reduce_case(mean, budget, 2)
        change = np.abs(coarse["B/D27"] / fine["B/D27"] - 1)
        lines.extend(case_lines(name, fine, change, "h"))

    lines.append("\nPlane Couette dissipation from published DNS production excess (Pirozzoli et al.)")
    lines.append("Both production columns use the matching differentiated DNS mean profile.")
    lines.append("y/h                " + " ".join(f"{x:6.2f}" for x in POINTS))
    for (name, mean, budget), (_, mean_thin, budget_thin) in zip(
        pirozzoli_couette_cases(1), pirozzoli_couette_cases(2), strict=True
    ):
        fine = reduce_case(mean, budget, 1)
        coarse = reduce_case(mean_thin, budget_thin, 1)
        change = np.abs(coarse["B/D27"] / fine["B/D27"] - 1)
        lines.extend(case_lines(name, fine, change, "h"))

    lines.append("\nPipe dissipation from published DNS production-to-loss ratio (Pirozzoli et al. 2021)")
    lines.append("Both production columns use the matching differentiated DNS mean profile.")
    lines.append("y/R                " + " ".join(f"{x:6.2f}" for x in POINTS))
    for (name, mean, budget), (_, mean_thin, budget_thin) in zip(
        pirozzoli_pipe_cases(1), pirozzoli_pipe_cases(2), strict=True
    ):
        fine = reduce_case(mean, budget, 1, radial=True)
        coarse = reduce_case(mean_thin, budget_thin, 1, radial=True)
        change = np.abs(coarse["B/D27"] / fine["B/D27"] - 1)
        lines.extend(case_lines(name, fine, change, "R"))
    output = "\n".join(lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


if __name__ == "__main__":
    main()
