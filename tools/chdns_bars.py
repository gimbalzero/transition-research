"""95% half-widths of the spectra and pair averages of a channel run, which chdns_stats.py gives as one average each.

    python tools/chdns_bars.py RUN_DIR OUT --t0 10 --t1 110 [--jobs 2]        writes OUT_bars.npz

Runs chdns_stats.py on every window of 5 time units, joins them to blocks of 5, 10 and 20 and takes the widest Student interval (condition C1:
only lengths with at least four blocks; if only 5 fits, doubled).  Same arrays and order as OUT_spectra.npz and OUT_pairs.npz; for the complex
pair averages the half-widths of the real and the imaginary part are stored as one complex number."""
import argparse
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import t as student


def half_width(x):
    """x[window of 5, ...] real"""
    out = []
    for m in (1, 2, 4):
        n = len(x) // m
        if n >= 4:
            b = np.stack([c.mean(0) for c in np.array_split(x, n)])
            out.append(student.ppf(0.975, n - 1) * b.std(0, ddof=1) / np.sqrt(n))
    if not out:
        return np.full(x.shape[1:], np.inf)
    return np.max(out, 0) * (2 if len(out) == 1 else 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("run")
    p.add_argument("out")
    p.add_argument("--t0", type=float, default=10.0)
    p.add_argument("--t1", type=float, default=110.0)
    p.add_argument("--jobs", type=int, default=2)
    q = p.parse_args()
    starts = np.arange(q.t0, q.t1 - 4.99, 5.0)
    with tempfile.TemporaryDirectory() as d:
        def one(i):
            subprocess.run([sys.executable, str(Path(__file__).with_name("chdns_stats.py")), q.run, f"{d}/{i}", "--t0", str(starts[i]), "--t1", str(starts[i] + 4.99)], check=True, stdout=subprocess.DEVNULL)
        with ThreadPoolExecutor(q.jobs) as pool:
            list(pool.map(one, range(len(starts))))
        keep = {}
        for part, keys in (("spectra", ("uu", "vv", "ww", "uv")), ("pairs", ("R",))):
            f = [np.load(f"{d}/{i}_{part}.npz") for i in range(len(starts))]
            for k in keys:
                x = np.stack([g[k] for g in f])
                keep[k] = (half_width(x.real) + 1j * half_width(x.imag)).astype(np.complex64) if np.iscomplexobj(x) else half_width(x).astype(np.float32)
                whole = np.load(f"{q.out}_{part}.npz")[k]
                print(f"{part} {k}: average of the windows against the whole average, largest difference {np.abs(x.mean(0) - whole).max() / np.abs(whole).max():.1e} of the largest value; "
                      f"half-width at the largest value {100 * np.abs(keep[k]).flat[np.abs(whole).argmax()] / np.abs(whole).max():.1f}%")
    np.savez_compressed(q.out + "_bars.npz", t0=q.t0, t1=q.t1, **keep)


if __name__ == "__main__":
    main()
