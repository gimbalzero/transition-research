"""Queue 4: compare wall-energy components at fixed outer height and matched Re_tau."""

import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from turbmom_wall_budget_dns import BUDGET, DATA, friction_reynolds


STATIONS = np.array([0.1, 0.3, 0.5])
VARIANTS = (slice(None), slice(None, None, 2), slice(1, None, 2))
PRIMARY = ("Hoyas–Jiménez", "Pirozzoli pipe 2024", "Pirozzoli open", "Pirozzoli Couette", "Schlatter–Örlü")
U2, V2, W2, K, UK, VK, WK, VW = range(8)


@dataclass
class Profile:
    family: str
    archive: str
    name: str
    retau: float
    eta: np.ndarray
    variance: np.ndarray


def outer_cases(folder, pattern, family, archive, components, *, rms, skiprows=0):
    for path in sorted(folder.glob(pattern)):
        eta, yplus, *component = np.loadtxt(path, comments=("%", "#", "*"), skiprows=skiprows,
                                          usecols=(0, 1, *components)).T
        variance = np.column_stack(component)
        if rms:
            variance = variance**2
        yield Profile(family, archive, path.stem, friction_reynolds(eta, yplus), eta, variance)


def pipe_cases():
    for directory, archive in ((DATA / "pipe_dns", "Pirozzoli pipe 2024"),
                               (BUDGET / "pipe_pirozzoli2021", "Pirozzoli pipe 2021")):
        for path in sorted(directory.glob("Pipe_profiles_Retau*.dat")):
            retau = float(re.search(r"Friction Reynolds number\s*=\s*([\d.eE+-]+)", path.read_text()).group(1))
            data = np.loadtxt(path, comments="%", usecols=(0, 3, 4, 5))
            yield Profile("pipe", archive, path.stem, retau, data[:, 0] / retau, data[:, 1:])


def open_cases():
    for path in sorted((DATA / "open_channel_dns").glob("oc_Retau*_profiles.dat")):
        props = path.with_name(path.name.replace("_profiles", "_flowprop"))
        retau = float(np.loadtxt(props, usecols=(1,)))
        data = np.loadtxt(path, usecols=(0, 2, 3, 4))
        yield Profile("open channel", "Pirozzoli open", path.stem, retau, data[:, 0] / retau, data[:, 1:])


def apg_cases():
    folder = DATA / "apg_kitsios2017"
    for row in np.loadtxt(folder / "stations.dat", dtype=str):
        tag, x, ut, d99 = row[:4]
        x, ut, d99 = float(x), float(ut), float(d99)
        path = folder / f"kitsios2017_{tag}_x{x:.1f}.dat"
        data = np.loadtxt(path, usecols=(0, 2, 3, 4))
        retau = d99 * ut / 0.000285714
        yield Profile("APG BL", f"Kitsios {tag}", path.stem, retau, data[:, 0] / d99, data[:, 1:] / ut**2)


def profiles():
    channel = DATA / "channel_dns"
    couette = DATA / "couette_dns"
    yield from outer_cases(channel, "hoyas_jimenez_*.prof", "channel", "Hoyas–Jiménez", (3, 4, 5), rms=True)
    yield from outer_cases(channel, "lozano_*.prof", "channel", "Lozano–Jiménez", (3, 4, 5), rms=True)
    for profile in outer_cases(BUDGET / "channel_lee_moser", "*_vel_fluc_prof.dat", "channel",
                               "Lee–Moser", (2, 3, 4), rms=False):
        tabulated_k = np.loadtxt(BUDGET / "channel_lee_moser" / f"{profile.name}.dat", comments="%", usecols=8)
        np.testing.assert_allclose(profile.variance.sum(axis=1) / 2, tabulated_k, rtol=1e-7, atol=1e-12)
        yield profile
    yield from pipe_cases()
    yield from outer_cases(BUDGET / "pipe_el_khoury", "pipe_*.dat", "pipe", "El Khoury", (4, 2, 3), rms=True)
    yield from open_cases()
    yield from outer_cases(couette, "coue*.dat", "Couette", "Pirozzoli Couette", (3, 4, 5), rms=True, skiprows=18)
    yield from outer_cases(couette, "Cou*.avg.txt", "Couette", "Hoyas–Oberlack", (3, 4, 5), rms=True)
    yield from outer_cases(DATA / "bl_dns", "vel_*.prof", "ZPG BL", "Schlatter–Örlü", (3, 4, 5), rms=True)
    yield from outer_cases(BUDGET / "zpg_sillero", "*.prof", "ZPG BL", "Sillero et al.", (2, 3, 4), rms=True)
    yield from apg_cases()


def sample(profile):
    results = []
    for selected in VARIANTS:
        eta = profile.eta[selected]
        if np.any(np.diff(eta) <= 0) or not eta[0] <= STATIONS[0] <= STATIONS[-1] <= eta[-1]:
            raise ValueError(f"Unusable station grid in {profile.name}")
        variance = np.column_stack([np.interp(STATIONS, eta, c[selected]) for c in profile.variance.T])
        if np.any(variance <= 0):
            raise ValueError(f"Nonpositive variance at requested stations in {profile.name}")
        k = variance.sum(axis=1) / 2
        shares = variance / k[:, None]
        np.testing.assert_allclose(shares.sum(axis=1), 2)
        results.append(np.column_stack((variance, k, shares, variance[:, V2] / variance[:, W2])))
    return np.array(results)


def interpolate(retau, values, at):
    if np.any(np.diff(retau) <= 0) or min(at) < retau[0] or max(at) > retau[-1]:
        raise ValueError("Archive interpolation would require extrapolation or a duplicate Reynolds number")
    columns = values.reshape(len(retau), -1).T
    return np.array([np.interp(np.log(at), np.log(retau), c) for c in columns]).T.reshape(len(at), *values.shape[1:])


def span(values):
    return f"[{values.min():+.4f},{values.max():+.4f}]"


def contrasts(cases):
    lines = ["\nCouette minus comparator over pairwise overlapping Re_tau ranges",
             "Columns at each height are ln((v2/w2)_C/(v2/w2)_other), v2+ difference, w2+ difference.",
             "Each interval spans the union of archive Re_tau knots and all three wall grids."]
    contrasts_by_pair = []
    for name, (family, r, values) in cases.items():
        if family != "Couette":
            continue
        for other, (kind, ro, vo) in cases.items():
            if kind in ("Couette", "APG BL"):
                continue
            lo, hi = max(r[0], ro[0]), min(r[-1], ro[-1])
            if hi < lo:
                continue
            knots = np.union1d(r, ro)
            knots = knots[(knots >= lo) & (knots <= hi)]
            components = [V2, W2, VW]
            a, b = values[..., components].copy(), vo[..., components].copy()
            a[..., 2], b[..., 2] = np.log(a[..., 2]), np.log(b[..., 2])
            delta = interpolate(r, a, knots) - interpolate(ro, b, knots)
            contrasts_by_pair.append(delta)
            lines.append(f"{name} / {other}, Re_tau {lo:.1f}–{hi:.1f}")
            for j, station in enumerate(STATIONS):
                d = delta[:, :, j, :]
                lines.append(f"  y/ell {station:.1f}  {span(d[..., 2])}  {span(d[..., 0])}  {span(d[..., 1])}")
    pooled = np.concatenate(contrasts_by_pair)
    lines.append(f"All {len(contrasts_by_pair)} overlapping archive pairs")
    for j, station in enumerate(STATIONS):
        d = pooled[:, :, j, :]
        lines.append(f"  y/ell {station:.1f}  {span(d[..., 2])}  {span(d[..., 0])}  {span(d[..., 1])}")
    return lines


def reynolds_trends(cases):
    lo = max(cases[name][1][0] for name in PRIMARY)
    hi = min(cases[name][1][-1] for name in PRIMARY)
    lines = [f"\nSame-window secants of v2/k, Re_tau {lo:.1f}–{hi:.1f}",
             "Ranges span the three wall grids at y/ell 0.1, 0.3, 0.5."]
    for name, (family, r, v) in cases.items():
        if r[0] <= lo < hi <= r[-1] and family != "APG BL":
            matched = interpolate(r, v, (lo, hi))
            s = (matched[1, ..., VK] - matched[0, ..., VK]) / np.log(hi / lo)
            mid = 2  # y/ell = 0.5
            changes = np.log(matched[1][:, mid, [V2, K]] / matched[0][:, mid, [V2, K]])
            lines.append(f"{name:23s} " + " ".join(span(s[:, j]) for j in range(len(STATIONS))))
            lines.append("  mid-layer dln(v2+), dln(k+)  " + " ".join(span(col) for col in changes.T))

    lines.append("\nArchive-wide and adjacent v2/k secants per e-fold (including both thinnings)")
    for name, (_, r, v) in cases.items():
        if len(r) < 2:
            continue
        adjacent = np.diff(v[..., VK], axis=0) / np.diff(np.log(r))[:, None, None]
        whole = (v[-1, :, :, VK] - v[0, :, :, VK]) / np.log(r[-1] / r[0])
        lines.append(f"{name:23s} Re_tau {r[0]:.1f}–{r[-1]:.1f}")
        lines.append("  whole    " + " ".join(span(whole[:, j]) for j in range(len(STATIONS))))
        lines.append("  adjacent " + " ".join(span(adjacent[:, :, j]) for j in range(len(STATIONS))))
    return lines


def main():
    lines = ["Cross-stream energy in wall DNS, queue 4, assumption ledger #3",
             "All components and k in wall units. Ratios use k = half the variance trace.",
             "Columns are y/ell, u2+, v2+, w2+, k+, u2/k, v2/k, w2/k, v2/w2, max thinning change (%)."]
    cases = defaultdict(list)
    families = {}
    grid_changes = []
    for profile in sorted(profiles(), key=lambda p: (p.family, p.archive, p.retau)):
        v = sample(profile)
        cases[profile.archive].append((profile.retau, v))
        families[profile.archive] = profile.family
        lines.append(f"\n{profile.family} | {profile.archive} | {profile.name} | Re_tau {profile.retau:.2f}")
        for j, station in enumerate(STATIONS):
            change = np.max(np.abs(v[1:, j] / v[0, j] - 1))
            grid_changes.append(change)
            metrics = " ".join(f"{x:8.4f}" for x in v[0, j])
            lines.append(f"  {station:.1f} {metrics}  {100 * change:5.2f}{'*' if change > 0.02 else ''}")
    lines.append(f"\n{len(grid_changes)} stations across {len(grid_changes) // len(STATIONS)} profiles. "
                 f"Largest relative thinning change {100 * max(grid_changes):.2f}%.")
    grouped = {name: (families[name], np.array([r for r, _ in records]), np.stack([v for _, v in records]))
               for name, records in cases.items()}
    lines.extend(contrasts(grouped))
    lines.extend(reynolds_trends(grouped))
    output = "\n".join(lines) + "\n"
    print(output, end="")
    Path(__file__).with_suffix(".log").write_text(output)


if __name__ == "__main__":
    main()
