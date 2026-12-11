"""Audit D41's fixed-profile comparisons under one velocity-edge definition."""

import numpy as np

import turbmom_d41_outer_length as d41


MODELS = ("A26", "A27", "A28")
THRESHOLDS = (0.985, 0.990, 0.995)


def velocity_crossing(y, U, target):
    crossings = np.flatnonzero((U[:-1] < target) & (U[1:] >= target))
    if not len(crossings):
        return None
    i = crossings[0]
    return float(np.interp(target, U[i:i + 2], y[i:i + 2]))


def profile_grid(profile, thin):
    meta = profile["s"]
    y, U = meta["y"], meta["U"]
    uv = profile["uv"]
    if thin:
        keep = np.unique(np.r_[np.arange(0, len(y), 2), len(y) - 1])
        y, U, uv = y[keep], U[keep], uv[keep]
    return y, U, uv


def sample(profile, threshold, thin):
    meta = profile["s"]
    y, U, uv = profile_grid(profile, thin)
    D = meta["D"] if threshold is None else velocity_crossing(y, U, threshold * meta["Ue"])
    if D is None:
        raise ValueError(f"Profile does not bracket the {threshold:g} edge velocity")
    nu = meta["D"] * meta["ut"] / meta["Ret"]
    quantities, sampled = d41.quant(y, U, uv, nu, meta["ut"], D, meta["Ue"])
    return dict(profile, q=quantities, s=sampled)


def model_values(profile, calibration, zpg, eta):
    raw, matched = d41.ratios(profile, calibration, zpg, eta)
    return [[ratios[key] for key in MODELS] for ratios in (raw, matched)]


def compare(groups, threshold, thin=False):
    zpg, apg, kitsios = [[sample(p, threshold, thin) for p in group] for group in groups]
    calibration = d41.zref(zpg)
    matrices = []
    for profiles in (apg, kitsios):
        matrices.append(np.array([[model_values(p, calibration, zpg, eta) for eta in d41.ETAS] for p in profiles]))
    return (zpg, apg, kitsios), matrices


def format_vector(vector):
    return "/".join(f"{value:.3f}" for value in vector)


def scores(matrix):
    return np.median(np.abs(np.log(matrix)), axis=(0, 1))


def report_comparison(groups, result, thinned, threshold):
    label = "Published archive edges" if threshold is None else f"Common first crossing at {threshold:.3f} Ue"
    sampled, matrices = result
    print(f"\n{label}")
    ranges = []
    for name, before, after in zip(("ZPG", "Bobke", "Kitsios beta 1"), groups, sampled, strict=True):
        delta = 100 * np.array([p["s"]["D"] / q["s"]["D"] - 1 for p, q in zip(after, before, strict=True)])
        ranges.append(f"{name} {delta.min():+.2f} to {delta.max():+.2f}%")
    print("  Change in edge thickness: " + "; ".join(ranges))

    zpg_re = [p["s"]["Ret"] for p in sampled[0]]
    outside = []
    for group in sampled[1:]:
        re_tau = np.array([p["s"]["Ret"] for p in group])
        outside.append(int(np.sum((re_tau < min(zpg_re)) | (re_tau > max(zpg_re)))))
    print(f"  Re_tau outside ZPG [{min(zpg_re):.0f}, {max(zpg_re):.0f}]: "
          f"Bobke {outside[0]}/{len(sampled[1])}, Kitsios {outside[1]}/{len(sampled[2])}")

    for source, values, thin in zip(("Bobke", "Kitsios beta 1"), matrices, thinned[1], strict=True):
        print(f"  {source} median model/data, eta = .3/.5/.7")
        medians = np.median(values, axis=0)
        for j, metric in enumerate(("raw", "Re-matched")):
            description = "  ".join(f"{key} {format_vector(medians[:, j, i])}" for i, key in enumerate(MODELS))
            print(f"    {metric}: {description}")
        mid = values[:, 1, 1, 0]
        print(f"    Re-matched A26 at eta .5: [{mid.min():.3f}, {mid.max():.3f}], "
              f"under unity {np.count_nonzero(mid < 1)}/{len(mid)}")
        change = 100 * np.max(np.abs(np.median(thin, axis=0) / medians - 1))
        print(f"    Largest median change with every second sample: {change:.2f}%")

    bobke = matrices[0]
    labels = np.array([p["case"] for p in sampled[1]])
    print("  Bobke median |log(model/data)| across all heights, A26/A27/A28")
    for j, metric in enumerate(("raw", "Re-matched")):
        matrix = bobke[:, :, j, :]
        score = scores(matrix)
        winners = [MODELS[np.argmin(scores(matrix[labels != case]))] for case in d41.CASES]
        print(f"    {metric}: {format_vector(score)}; without {','.join(d41.CASES)}: {','.join(winners)}")


def common_coverage(groups):
    coverage = []
    for group in groups:
        complete = []
        for profile in group:
            for thin in (False, True):
                y, U, _ = profile_grid(profile, thin)
                Ue = profile["s"]["Ue"]
                missing = [edge for edge in THRESHOLDS if velocity_crossing(y, U, edge * Ue) is None]
                if missing:
                    name = profile.get("name", profile.get("Reth"))
                    print(f"  {name}: missing crossings {missing}, max(U/Ue) {np.max(U)/Ue:.6f}; "
                          f"{'thinned' if thin else 'native'} grid")
                    break
            else:
                complete.append(profile)
        coverage.append(complete)
    return coverage


def main():
    zpg = [dict(profile, uv=profile["a"][:, 6]) for profile in d41.zpg_rows()]
    bobke = d41.apg_stations(zpg)
    kitsios = [p for p in d41.kitsios_stations() if p["case"] == "beta1"]
    groups = (zpg, bobke, kitsios)
    print("D41 edge alignment audit, fixed profiles, 10 ZPG / 25 Bobke / 3 Kitsios beta 1")
    print("First crossings use D41's archive edge velocities; method has no fitted threshold.")
    for threshold in (None, 0.990):
        report_comparison(groups, compare(groups, threshold), compare(groups, threshold, thin=True), threshold)
    print("\nThreshold sensitivity on profiles with all crossings on both grids")
    groups = common_coverage(groups)
    print(f"  Common coverage: {len(groups[0])} ZPG / {len(groups[1])} Bobke / {len(groups[2])} Kitsios beta 1")
    for threshold in THRESHOLDS:
        report_comparison(groups, compare(groups, threshold), compare(groups, threshold, thin=True), threshold)


if __name__ == "__main__":
    main()
