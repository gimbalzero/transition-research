"""Makes logs/share_rows/ from the raw runs: the measured series only, single precision. python share_rows.py RAW OUT"""
import sys, glob, os, numpy as np
for f in sorted(glob.glob(sys.argv[1] + "/*.npz")): np.savez_compressed(os.path.join(sys.argv[2], os.path.basename(f)), ser=np.load(f)["ser"].astype("f4"))
