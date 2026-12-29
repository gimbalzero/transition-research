"""Small files for replaying logs/carry.log.txt: python carry_reduce.py RUNDIR OUTDIR
kx summed over waves, unit by unit; kh replaced, after t = 200, by its mean over that time (all that carry_read.py uses of it)."""
import sys, glob, os, numpy as np
for f in sorted(glob.glob(sys.argv[1] + "/*.npz")):
    z = np.load(f); m = z["row"][:, 0] > 200; h = np.zeros_like(z["kh"]); h[m] = z["kh"][m].mean(0)
    np.savez_compressed(os.path.join(sys.argv[2], os.path.basename(f)), row=z["row"], kx=z["kx"].sum(2, keepdims=True), kh=h)
