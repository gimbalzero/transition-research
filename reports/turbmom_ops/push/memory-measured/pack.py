"""python pack.py SETDIR OUT.npz : all finished windows of a set in one small file (single precision; spectrum averaged over a window). Prints counts only."""
import glob, re, sys
import numpy as np
f = sorted(glob.glob(sys.argv[1] + "/w_*_????.npz"), key=lambda s: tuple(map(int, re.findall(r"w_(\d+)_(\d+)", s)[0]))); z = [np.load(x) for x in f]
o = {k: np.array([q[k] for q in z]).astype(np.float32) for k in z[0].files if k not in ("cross", "spec")}
np.savez_compressed(sys.argv[2], spec=np.array([q["spec"].mean(0) for q in z]).astype(np.float32), seed=[int(re.findall(r"w_(\d+)_", x)[0]) for x in f], **o); print(len(f), "windows packed")
