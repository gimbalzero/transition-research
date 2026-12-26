"""One run of form 1c on a plane channel with the test bench: python tools/v2_bench_channel.py RUN DIR [--resume]
RUN: A1 A2 A3 A4a A4b A4c B1 B2 N (reports/turbmom_ops/push/bench/plan.md).  States go to DIR (never into the repository); the log holds nothing that plan's section 4 forbids.
Through tools/run_resumable.sh: an existing state is always continued."""
import hashlib
import json
import os
import pickle
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402

#      size, ages, start energy or the run whose end state is taken, border (None: no cap), added energy
RUNS = {"A1": ("A", "plan", 6.0, 1e-6, 0), "A2": ("A", "plan", 1.0, 1e-6, 0), "A3": ("A", "fine", "A1", 1e-6, 0), "A4a": ("A", "plan", "A1", 1e-5, 0), "A4b": ("A", "plan", "A1", 1e-7, 0), "A4c": ("A", "plan", "A1", 1e-6, 1e-5),
        "B1": ("B1", "plan", "A1", 1e-6, 0), "B2": ("B2", "plan", "A1", 1e-6, 0), "N": ("A", "plan", 6.0, None, 0)}


def channel(size, Re):
    Kx, Kz, box, Nv = Go.SIZES[size]
    return B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re)


def main(name, folder, Re=150.0):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    size, ages, source, border, add = RUNS[name]
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed = open(folder / f"{name}_guard.closed", "a")                  # never read into a log: it holds Re_b
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    ch = channel(size, Re)
    memory = B.Form1c(cap=border is not None, border=border or 1e-6, pool=pool)
    path = folder / f"{name}.state"
    if path.exists():
        with open(path, "rb") as f:
            st = pickle.load(f)
        print("resumed after round", st["n"], flush=True)
    else:
        if isinstance(source, str):
            with open(folder / f"{source}.state", "rb") as f:
                end = pickle.load(f)
            Um, R = end["U"], end["R"]
            if RUNS[source][0] != size:
                Um, R = Go.carry(channel(RUNS[source][0], Re), ch, Um, R)
        else:
            Um, R = Go.start(ch, source)
        if add:
            R = R + add * np.linalg.eigvalsh(R)[..., -1][..., None, None] * B.empty(ch)
        st = Go.Run.fresh(Um, R)
        print("%s: Re_tau %g, waves up to %d and %d, %d modes, box %.3f x %.3f, ages %s, border %s, start %s" % (name, Re, ch.net.nx - 1, ch.net.nz - 1, 2 * ch.n - 2 >> 1, 2 * np.pi / ch.net.kx[1], 2 * np.pi / ch.net.kz[1], Go.AGES[ages], border, source), flush=True)
    copy = Path(tempfile.gettempdir()) / "bench_copies"
    copy.mkdir(exist_ok=True)
    run = Go.Run(ch, memory, B.ages(*Go.AGES[ages]), st, path=path, second=copy / f"{name}.state", tell=lambda t: print(t, flush=True))
    state = "clear"
    try:
        with guard.solve("plane", Re_tau=Re) as s:
            while run.st["word"] is None:
                run.round()
            try:
                s.result(Re_tau=Re, Re_b=Re * run.st["end"]["bulk_"])
            except Exception as e:
                state = "stopped by the guard" if type(e).__name__ == "NearRow" else "refused by the guard"
                raise
        guard.close()
    except Exception as e:
        print("guard or run ended with", type(e).__name__, file=closed, flush=True)
        if state == "clear":
            raise
    print("row guard:", state)
    if state != "clear":                                                 # no further output: the coordinator decides
        return
    st = run.st
    print("WORD %s: %s  after %d evaluations" % (name, st["word"], st["n"]))
    if st.get("moved") is not None:
        print("numbers moved by %.2f%% while the residuals fell tenfold" % (100 * st["moved"]))
    if isinstance(source, str):
        with open(folder / f"{source}.state", "rb") as f:
            e = pickle.load(f)["end"]
        print("against %s, in per cent: bulk velocity %.2f, energy %.2f, largest <uv> %.2f" % (source, *(100 * (st["end"][k] / e[k] - 1) for k in ("bulk_", "energy", "share"))))
    R = st["R"]
    parts = ch.energies(R)
    print("uu, vv, ww by height (distance from the wall over half gap), each over its own largest")
    for j in range(0, ch.nh, 2):
        print("  %.4f  %.3f %.3f %.3f" % (1 + ch.y[j], *(parts[:, j] / parts.max(1))))
    e = ch.mult * np.einsum("swaa->w", R).real
    print("energy by wave over the largest wave; rows kz, columns kx")
    print(np.array2string((e / ch.mult.clip(1)).reshape(ch.net.nz, ch.net.nx) / (e / ch.mult.clip(1)).max(), precision=3, suppress_small=True, max_line_width=200))
    print("cuts by age:", st["last"]["cuts"])
    print("state: sha256 %s, %d bytes" % (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_size))
    with open(folder / f"{name}.word", "w") as f:
        json.dump(dict(word=st["word"], n=st["n"]), f)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
