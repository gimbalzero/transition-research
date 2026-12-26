import sys, time, pickle, numpy as np
from run import run
reading = sys.argv[1]
def key(r, N, d0, M, T):
    Tk, B = r['snap'][max(r['snap'])]
    return Tk, B
jobs = [(14, d0, 6, M) for d0 in (0.02, 0.01, 0.005, 0.0025, 0.00125) for M in (1, 0)] + [(N, 0.005, 6, M) for N in (10, 18) for M in (1, 0)]

jobs.sort(key=lambda j: j[0]**2/j[1])
for N, d0, T, M in jobs:
    out = 'N%d_%s_d%g_T%g_M%d.pkl' % (N, reading, d0, T, M)
    r = run(N, reading, d0, T, M, out)
    Tk, B = r['snap'][max(r['snap'])]
    print(out, 'T', ' '.join('%.6f' % x for x in Tk[[6, 4, 7]]), 'B', ' '.join('%.6f' % x for x in B.real), 'h11', ' '.join('%.5f' % r['h11'][m] for m in (0.1, .3, 1)), 'wm1 %.6f wm3 %.6f m1 %.6f m3 %.6f odd %.0e Bmax %.6f sum %.0e imB %.0e consist %.0e %.0fs' % (*r['mom'], r['odd'], r['Bmax'], Tk.sum(), np.abs(B.imag).max(), r['consist'], r['time']), flush=True)
