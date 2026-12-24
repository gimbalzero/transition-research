"""Launder-Sharma, SPEC section 8 check 3: the two codes on every wall-bounded verification case, normal and extreme (none
is a row).  First code: turbmom.b1d_ke, the finest grid of its SPEC section 4 sequence (the status run's saved values,
out/b1d_ke_status; run turbmom_b1d_ke_status.py first, or this script runs it).  Second code: turbmom.b1d_ke_second,
spectral elements, written from the two pages by another session.  Pass: every output within 0.1 %, with the second code
settled under its own refinement."""
import json
import signal
import sys
import time
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_ke_common import CASES, ROOT, WALL, not_a_row, tag
import turbmom_b1d_ke_status as status
from turbmom import b1d_ke_second as second

CKPT = ROOT / "out" / "b1d_ke_compare"
LIMIT = 600                                                     # seconds per case for the second code


def job(name):
    case = CASES[name]
    not_a_row(case)
    key = tag("src/turbmom/b1d_ke_second.py", "src/turbmom/b1d_second.py") + json.dumps(case, sort_keys=True)
    saved = CKPT / f"{name}.json"
    if saved.exists() and json.loads(saved.read_text())["tag"] == key:
        return json.loads(saved.read_text())
    np.seterr(all="ignore")
    t = time.time()

    def out_of_time(*_):
        raise TimeoutError(f"no answer within {LIMIT} s")

    signal.signal(signal.SIGALRM, out_of_time)
    signal.alarm(LIMIT)
    try:
        got = second.solve(case)
    except Exception as exc:                                    # noqa: BLE001  printed, never hidden
        got = dict(settled=False, error=f"{type(exc).__name__}: {exc}"[:200])
    finally:
        signal.alarm(0)
    plain = {k: (v if isinstance(v, (str, bool)) or v is None else float(v) if np.isscalar(v) else str(v)[:200])
             for k, v in got.items() if not isinstance(v, (dict, list, tuple))}
    out = dict(tag=key, name=name, second=plain, seconds=round(time.time() - t))
    CKPT.mkdir(parents=True, exist_ok=True)
    saved.write_text(json.dumps(out))
    return out


def main():
    names = sys.argv[1:] or WALL
    print("Launder-Sharma, two codes on the verification cases" + tag("src/turbmom/b1d_ke_second.py",
                                                                      "src/turbmom/b1d_second.py"), flush=True)
    with Pool(4) as pool:
        first = {r["name"]: r for r in pool.imap_unordered(status.job, names, chunksize=1)}
        other = {r["name"]: r for r in pool.imap_unordered(job, names, chunksize=1)}
    bad = 0
    for name in names:
        for x in first[name]["lines"]:
            q, b = x["quantity"], other[name]["second"]
            a = x["finest_value"]
            head = f"{name:24s} {q:15s}"
            if a is None or q not in b:
                print(f"{head} NOT COMPARED  first {a}  second {b.get(q)} {b.get('error', '')}")
                bad += 1
                continue
            diff = 100 * (b[q] / a - 1)
            ok = abs(diff) <= 0.1 and bool(b.get("settled"))
            bad += not ok
            print(f"{head} first {a:.7g}  second {b[q]:.7g}  difference {diff:+.4f} %  "
                  f"{'PASS' if ok else 'FAIL' if b.get('settled') else 'second not settled'}")
    print(f"not passed: {bad}")


if __name__ == "__main__":
    main()
