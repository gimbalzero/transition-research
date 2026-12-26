"""Time and peak memory of one evaluation at B = 100 on the made-up state r* (../k7.py state, s = 1), the parts of turbmom.loglayer_rounds.Rounds.evaluate in its order:
h settled from nothing, memory marched with the cap, gain and loss.  Nothing is renewed and nothing of the result is printed: form 1c is not solved.
usage: timing_one.py coarse|fine|tiny workers scratch [repetitions of h already done]
h is saved after every repetition; with the fourth argument the run goes on from the saved h (settle's loop depends on h alone)."""
import os
import resource
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/", 2)[0], __file__.rsplit("/reports/", 1)[0] + "/src"]
import k7  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs  # noqa: E402

name, workers, scratch = sys.argv[1], int(sys.argv[2]), sys.argv[3]
d, step, nt, dp, far, da = {"coarse": (0.14, 0.7, 7, 0.1, 0.09, 0.3), "fine": (0.1, 0.5, 10, 0.07, 0.065, 0.21), "tiny": (0.25, 1.4, 3, 0.25, 0.2, 0.6)}[name]
B, y0, y1, fine = 100.0, 0.01, 8.0 if name == "tiny" else 60.0, 0.75
done = int(sys.argv[4]) if len(sys.argv) > 4 else 0
most = int(os.environ.get("MOST", 12))                                 # repetitions of h at most, those done before included
start = last = time.time()
cpu = time.process_time()


def say(text):
    global last, cpu
    print(f"{text};  wall {time.time()-last:.0f} s, cpu {time.process_time()-cpu:.0f} s, peak so far {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB", flush=True)
    last, cpu = time.time(), time.process_time()


h = Heights(y0, y1, d, step)
P = Pairs(h, nt, dp=dp, far=far, fine=fine, plow=h.yr[0])
ages, clock = Ages(y0, da, 12.0), Ages(0.05, da, 12.0 / y0)
X = Exchange(P, ages, clock, 3 * y0, 3, workers=workers, low=bool(os.environ.get("LOW")))  # LOW=1: less memory
R = k7.state(h, P.tin, 1.0)
say(f"{name}: heights {h.N}, directions {nt}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {len(ages.s)}, clock {len(clock.s)}, workers {workers}: set up")
mem = Memory(X, 1 / B, True, 1e-6, 2)


def each(text):
    np.save(f"{scratch}/h_{name}.tmp.npy", mem.h)
    os.replace(f"{scratch}/h_{name}.tmp.npy", f"{scratch}/h_{name}.npy")
    say(f"{text} (counted from repetition {done + 1})" if done else text)


if done:
    mem.h = np.load(f"{scratch}/h_{name}.npy")
if done < most:
    say(f"h done, last gap {mem.settle(R, 2e-3, most - done, each):.1e}")
else:
    print(f"h taken as saved after {done} repetitions, not settled further", flush=True)
G = mem.march(R)
np.save(f"{scratch}/G_{name}.npy", G)                                     # gain and loss can be run again from it
say(f"march with cap done, problems without certificate {mem.capped.bad}")
F, S = X(G, R)
say("gain and loss done")
print(f"whole evaluation: wall {(time.time()-start)/60:.1f} min")
