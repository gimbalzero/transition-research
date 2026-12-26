"""Condition 6 of the ruling on factor_search_plan.md: what the driver does when the row guard refuses.  The refusal is forced (made-up answers of the guard); C7's flow, short road, no number of a flow printed."""
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import v2_bench_factor_search as V  # noqa: E402

V.LADDER, V.MODES, V.HARD, V.TIMES = [(20, 10), (20, 2.5)], 12, 1, (1.2, 2.0)
V.NO_NEW_Q = V.STOP = V.NO_WALL = 4e9
plain, asked, REFUSE = V.guarded, [], {}


def forced(ch, name, folder, solve):
    asked.append(name)
    return (REFUSE[name], None) if name in REFUSE else plain(ch, name, folder, solve)


def quiet(text):
    if text.startswith(("(a)", "WORD")) or "blew" in text or "ended by" in text:
        print("  " + text.split("; steps")[0], flush=True)


if __name__ == "__main__":
    V.guarded, V.say, V.print = forced, quiet, lambda *a, **k: None
    with ProcessPoolExecutor(4) as pool:
        base = Path(tempfile.mkdtemp())
        for title, name, how in (("refused in S1", "S1", "no such flow"), ("refused in S2, after a good S1", "S2_from_t2", "near a row")):
            REFUSE.clear()
            REFUSE[name] = how
            asked.clear()
            print(title + ":", flush=True)
            V.part_a(base, pool)
            REFUSE.clear()                                               # the guard would now say yes: the refusal must stand all the same
            asked.clear()
            print(" the same command again, guard no longer refusing:", flush=True)
            V.part_a(base, pool)
            print("  solves asked for: %d" % len(asked), flush=True)
            (base / f"{name}.refused").unlink()
    print("condition 6: a refusal ends (a) as 'guard', and stands")
