"""Sign-only replay of the free-shear solves of the scored rows: counts of non-positive k, omega, n~ and nu_t at the
solved nodes of every accepted and check solve.  Solves exactly as tools/b1d_run_rows.py does (same function, same
limits) and throws the records away: no S, width or length is kept or printed, and an error prints its type only.

    python tools/b1d_free_signs.py MODEL INDEX [--free-root DIR]     # MODEL sa|kw|sst, INDEX as in the F7 part
    python tools/b1d_free_signs.py MODEL verification                # mixing r = 0.3, never a row
"""
import argparse
import contextlib
import hashlib
import os
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import numpy as np  # noqa: E402

import b1d_run_rows as R  # noqa: E402


@contextlib.contextmanager
def silent():
    """nothing the solver or LAPACK writes reaches the screen."""
    sys.stdout.flush()
    sys.stderr.flush()
    saved, null = (os.dup(1), os.dup(2)), os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)
    os.dup2(null, 2)
    try:
        yield
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(saved[0], 1)
        os.dup2(saved[1], 2)
        for fd in (*saved, null):
            os.close(fd)


def count_nodes(layer, U, model):
    """(node values <= 0, omega nodes under the residual's 1e-30 floor) at the solved nodes."""
    s = slice(1 if layer.kind == "mixing" else 0, layer.n - 1)          # not the Dirichlet ambient nodes
    fields = [U["nt"]] if model == "sa" else [U["k"], U["w"], layer.eddy(U, layer.central(U["f"]))]
    bad = int(sum(np.sum(~(v[s] > 0)) for v in fields))
    return bad, 0 if model == "sa" else int(np.sum(~(U["w"][s] >= 1e-30)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("model", choices=("sa", "kw", "sst"))
    ap.add_argument("index")
    ap.add_argument("--free-root", default=str(ROOT))
    a = ap.parse_args(argv)
    free = R.load(a.free_root, "b1d_free")
    if a.index == "verification":
        name, flow, limit = "mixing_r03", "mixing_r03", lambda s: 1e-3 * abs(s)
    else:
        rows = R.S.load_rows()
        name = [r for r, row in rows.items() if row["family"] == "F7"][int(a.index)]
        row, flow = rows[name], name.split(".")[-1]
        limit = lambda s: R.S.step2_limit(row, s)  # noqa: E731
    source = hashlib.sha256((Path(a.free_root) / "src/turbmom/b1d_free.py").read_bytes()).hexdigest()
    print(f"signs: {name} {a.model}; b1d_free.py sha256:{source}", flush=True)
    original = free.FreeRun.solve
    for k, mult in ((1, 1.0), (2, 10.0)):
        count = dict(accepted=0, negative_or_zero=0, under_floor=0)

        def solve(self, layer, U, g, edge, cold=False, count=count):
            ok = original(self, layer, U, g, edge, cold)
            if ok:
                count["accepted"] += 1
                bad, low = count_nodes(layer, U, a.model)
                count["negative_or_zero"] += bad
                count["under_floor"] += low
            return ok

        free.FreeRun.solve = solve
        ended = "ran"
        try:
            with silent(), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                np.seterr(all="ignore")
                R.free_start(free, flow, a.model, mult, limit)
        except Exception as exc:  # noqa: BLE001  the message could hold a value
            ended = f"raised {type(exc).__name__}"
        finally:
            free.FreeRun.solve = original
        print(f"start {k}: {ended}; accepted solves {count['accepted']}; node values <= 0: {count['negative_or_zero']}; "
              f"omega nodes under 1e-30: {count['under_floor']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
