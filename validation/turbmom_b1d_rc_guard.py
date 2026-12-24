"""S-A-RC / SST-VRC: the matrix guard (`b1d_rc.guarded_splu`) changes no result of off-row stand-ins.  `run_case` is
run with the sources of the launch commit (no guard) and with those of the working tree, one process each, and the
whole returned records are compared exactly.  Also counted: how often the guard fired.  No row is solved."""
import pickle
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LAUNCH = "214ddad980cb3a6e46c44a6fc3e01117123a16b6"
RUNS = [("rotating_channel", "sa", {}), ("rotating_channel", "sst", dict(nmax=800)), ("rotating_pipe", "sa", {}),
        ("rotating_pipe", "sst", {}), ("curved_channel", "sa", {}), ("curved_channel", "sst", {})]


def child(src, result):
    sys.path.insert(0, str(ROOT / "validation"))
    from turbmom_b1d_rc_common import CASES              # refuses a row; puts the working tree's src on the path
    from turbmom_b1d_rc_runcase import stand_ins
    for name in [m for m in sys.modules if m == "turbmom" or m.startswith("turbmom.")]:
        del sys.modules[name]
    sys.path.insert(0, src)
    from turbmom import b1d_rc
    assert Path(b1d_rc.__file__).resolve().is_relative_to(Path(src).resolve())
    real, fired, out = getattr(b1d_rc, "guarded_splu", None), [0], {}
    if real is not None:
        def counted(A, *args, **kw):
            try:
                return real(A, *args, **kw)
            except RuntimeError as exc:
                fired[0] += "treated as singular" in str(exc)
                raise
        b1d_rc.guarded_splu = counted
    for name, model, kw in RUNS:
        case, beside, fired[0] = CASES[name], {}, 0
        records = b1d_rc.run_case(case, stand_ins(case["flow"]), model, beside=beside, **kw)
        out[name, model] = (repr((records, beside)), fired[0])
    Path(result).write_bytes(pickle.dumps(out))


def main():
    np.set_printoptions(threshold=10**9, precision=17)
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "-C", str(ROOT), "archive", LAUNCH, "src"], check=True, capture_output=True)
        subprocess.run(["tar", "-x", "-C", tmp], input=tar.stdout, check=True)
        procs = [subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "child", str(src), f"{tmp}/{k}.pkl"])
                 for k, src in (("old", Path(tmp) / "src"), ("new", ROOT / "src"))]
        if any([p.wait() for p in procs]):
            raise SystemExit("a child failed")
        old, new = (pickle.loads(Path(f"{tmp}/{k}.pkl").read_bytes()) for k in ("old", "new"))
    print(f"matrix guard: records of off-row stand-ins, launch commit {LAUNCH[:7]} against the working tree")
    bad = 0
    for name, model, kw in RUNS:
        same = old[name, model][0] == new[name, model][0]
        bad += not same
        print(f"{name:18s} {model:4s} {str(kw):14s} {'identical' if same else 'DIFFERENT'}, "
              f"{len(new[name, model][0])} characters, guard fired {new[name, model][1]} times")
    print("PASS" if not bad else "FAIL")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:
        np.seterr(all="ignore")
        np.set_printoptions(threshold=10**9, precision=17)
        child(*sys.argv[2:4])
    else:
        sys.exit(main())
