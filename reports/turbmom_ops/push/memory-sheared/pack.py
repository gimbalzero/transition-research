"""python pack.py SETDIR OUT.npz : all finished windows of a set in one file, single precision. Prints the count only."""
import glob, re, sys
import numpy as np
f = sorted((x for x in glob.glob(sys.argv[1] + "/w_*.npz") if ".tmp." not in x), key=lambda s: tuple(map(int, re.findall(r"w_(\d+)_(\d+)", s)[0]))); z = [np.load(x) for x in f]
np.savez_compressed(sys.argv[2], name=[re.findall(r"w_\d+_\d+", x)[0] for x in f], cl=z[0]["cl"], **{k: np.array([q[k] for q in z]).astype(np.float32) for k in z[0].files if k != "cl"}); print(len(f), "windows packed")
