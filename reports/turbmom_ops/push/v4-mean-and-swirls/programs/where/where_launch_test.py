"""Tries to break the launcher on short runs (no planned length, stresses never printed). python where_launch_test.py DIR (a new directory)"""
import sys, os, time, signal, subprocess, glob, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import where as w
w.FULL = {20: 160, 40: 1000}; w.TWIN = {20: 160, 40: 1000}; J = lambda: [("U", 20, "flow", 0, 1), ("U", 20, "flow", 0, 2), ("U", 20, "streak", 1, 1), ("U", 20, "hub", 1, 2)]
if sys.argv[1] == "one": w.one(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7])); sys.exit()
if sys.argv[1] == "go": w.run(sys.argv[2], J, float(sys.argv[3])); sys.exit()
top = os.path.abspath(sys.argv[1]); os.makedirs(top); me = [sys.executable, os.path.abspath(__file__), "go"]
def solvers(d): return sum(open(p, "rb").read().split(b"\0")[0].decode(errors="ignore") == os.path.join(d, "ex") for p in glob.glob("/proc/[0-9]*/cmdline") if os.path.exists(p))
def go(d, cap): r = subprocess.run(me + [d, str(cap)], capture_output=True, text=True); return (r.stdout.strip().split("\n") or [""])[-1] or r.stderr.strip().split("\n")[-1]
a, b = top + "/whole", top + "/broken"; print("undisturbed:", go(a, 1e9))
print("cap of 12 s:", go(b, 12)); time.sleep(1); print("  solvers alive after it:", solvers(b))
p = subprocess.Popen(me + [b, "1e9"], stdout=subprocess.DEVNULL); time.sleep(5); print("second launcher on the same directory:", go(b, 1e9)); n = solvers(b); p.send_signal(signal.SIGKILL); p.wait(); time.sleep(1); print("launcher killed with %d solvers at work; alive after it: %d" % (n, solvers(b)))
print("called again:", go(b, 1e9)); same = [np.array_equal(np.load(f"{a}/{w.key(j)}.npz")[q], np.load(f"{b}/{w.key(j)}.npz")[q]) for j in J() for q in ("uv", "E", "bal")]
print("bit-identical to the undisturbed runs: %d of %d; batches %s" % (sum(same), len(same), [len(np.load(f"{b}/{w.key(j)}.npz")["uv"]) for j in J()]))
