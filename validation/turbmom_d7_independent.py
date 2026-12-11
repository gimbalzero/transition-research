"""Reproduce D7 duct bulk velocities from the written equations and DNS profiles."""

import re
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402

C = 0.1374
CD = 0.8371
WALL_SCALE = 25.2
PATCH_END = 60.0
K_EQUILIBRIUM = np.sqrt(2.0 / (C * CD))
GRID_TOLERANCE = 0.02
REFERENCE_TOLERANCE = 0.3
GRIDS = (800, 1600, 3200)


def mesh(start, end, cells):
    angle = np.linspace(0.0, np.pi, cells + 1)
    faces = start + (end - start) * np.sin(0.5 * angle) ** 2
    return faces, 0.5 * (faces[:-1] + faces[1:]), np.diff(faces)


def length(y, stress_width):
    return 1.0 / np.hypot(1.0 / (1.43 * y), 1.0 / stress_width)


def bulk_velocity(retau, radial_power, cells, patched):
    """Solve the steady k budget with integrated cell sources and face fluxes."""
    start = PATCH_END if patched else 0.0
    stress_width = retau / (radial_power + 2)
    faces, y, dy = mesh(start, retau, cells)
    tau = 1.0 - y / retau
    area = (1.0 - faces / retau) ** radial_power
    volume = dy * tau**radial_power
    mixing_length = length(y, stress_width)

    if patched:
        wall_k = K_EQUILIBRIUM * (1.0 - start / retau)
        wall_nut = C * np.sqrt(wall_k) * length(start, stress_width)
        k = K_EQUILIBRIUM * tau
    else:
        wall_k = wall_nut = 0.0
        mixing_length *= -np.expm1(-y * np.sqrt(tau) / WALL_SCALE)
        k = K_EQUILIBRIUM * tau * (-np.expm1(-y / WALL_SCALE)) ** 2

    conductance = np.empty(cells + 1)
    conductance[0] = area[0] * (1.0 + wall_nut) / (y[0] - start)
    conductance[-1] = 0.0  # symmetry at the centre
    center_distance = np.diff(y)
    face_weight = (faces[1:-1] - y[:-1]) / center_distance
    matrix = np.zeros((3, cells))
    for _ in range(30000):
        sqrt_k = np.sqrt(k)
        nut = C * sqrt_k * mixing_length
        shear = tau / (1.0 + nut)
        face_nut = nut[:-1] + face_weight * np.diff(nut)
        conductance[1:-1] = area[1:-1] * (1.0 + face_nut) / center_distance
        sink = CD * sqrt_k / (2.0 * mixing_length)
        matrix[1] = conductance[:-1] + conductance[1:] + volume * sink
        matrix[0, 1:] = matrix[2, :-1] = -conductance[1:-1]
        rhs = volume * nut * shear**2
        rhs[0] += conductance[0] * wall_k
        next_k = solve_banded((1, 1), matrix, rhs)
        if np.max(np.abs(next_k - k)) < 1e-9:
            break
        k += 0.35 * (next_k - k)
    else:
        raise RuntimeError(f"Energy solve failed at Re_tau={retau}, patched={patched}")

    bulk = np.dot(dy, shear * tau ** (radial_power + 1))
    if patched:
        _, patch_y, patch_dy = mesh(0.0, PATCH_END, cells // 4)
        patch_tau = 1.0 - patch_y / retau
        mixing_length = 0.401 * patch_y * (-np.expm1(-patch_y / WALL_SCALE))
        patch_shear = 2.0 * patch_tau / (1.0 + np.sqrt(1.0 + 4.0 * mixing_length**2 * patch_tau))
        bulk += np.dot(patch_dy, patch_shear * patch_tau ** (radial_power + 1))
    return bulk


def reference_rows(log_name, start, end):
    """Read the fine member of each pair from the published log section."""
    log = (ROOT / "validation" / log_name).read_text()
    section = log.split(start, 1)[1].split(end, 1)[0]
    rows = {}
    for line in section.splitlines():
        pairs = re.findall(r"[+-]\d+\.\d+/\s*([+-]\d+\.\d+)", line)
        if pairs:
            rows[line.split()[0]] = [float(value) for value in pairs]
    return rows


def report(profiles, references, patched):
    max_grid_change = np.zeros(len(GRIDS) - 1)
    mismatches = []
    print("case             800       1600       3200       ref     delta")
    for profile in profiles:
        pipe = profile.geometry == "pipe"
        dns_bulk = profile.bulk()
        errors = [
            100.0 * (bulk_velocity(profile.Re_tau, int(pipe), size, patched) / dns_bulk - 1.0)
            for size in GRIDS
        ]
        max_grid_change = np.maximum(max_grid_change, np.abs(np.diff(errors)))
        name = profile.name
        error_columns = "   ".join(f"{error:+8.3f}" for error in errors)
        if name in references:
            reference = references[name]
            delta = errors[-1] - reference
            print(f"{name:<13} {error_columns}   {reference:+7.2f}   {delta:+7.3f}")
            if abs(delta) > REFERENCE_TOLERANCE:
                mismatches.append(name)
        else:
            print(f"{name:<13} {error_columns}        --        --")

    for coarse, fine, change in zip(GRIDS[:-1], GRIDS[1:], max_grid_change, strict=True):
        print(f"Largest grid difference ({coarse} to {fine}): {change:.4f} percentage points")
    if max_grid_change[-1] > GRID_TOLERANCE:
        raise RuntimeError(f"Finest grid change exceeds {GRID_TOLERANCE} percentage points")
    detail = ", ".join(mismatches) if mismatches else "none"
    print(f"Cases outside the {REFERENCE_TOLERANCE:.1f}-point reproduction margin: {detail}")


def main():
    r94_rows = reference_rows("turbmom_r94_ducts.log", "D7 pair (L, 2L):", "D23 pair")
    d7_rows = reference_rows("turbmom_d7_same_width.log", "exponent 2.0", "exponent 1.5")
    profiles = [p for p in load_all() if p.name in r94_rows]
    if len(profiles) != len(r94_rows):
        raise RuntimeError("R94 comparison set does not match the loaded DNS profiles")
    historical = {}
    for geometry in ("channel", "pipe"):
        names = [p.name for p in profiles if p.geometry == geometry][1:]
        historical.update(zip(names, d7_rows[geometry], strict=True))

    print("Independent D7 duct reproduction, bulk-velocity errors in percent")
    print(f"Log-equilibrium k+: {K_EQUILIBRIUM:.5f}")
    print("Stress-width ratios W/ell: channel 1/2, pipe 1/3")
    print("\nR94 to-wall, compared with a = 1")
    report(profiles, {name: row[2] for name, row in r94_rows.items()}, patched=False)
    print("\nHistorical near-wall patch, compared with exponent 2")
    report(profiles, historical, patched=True)


if __name__ == "__main__":
    main()
