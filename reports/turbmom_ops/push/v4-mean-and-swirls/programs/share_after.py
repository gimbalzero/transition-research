"""After the fact, no word hangs on it: how the shared part's energy goes with the number of copies. python share_after.py DIR"""
import sys, numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else "."); import share_read as r
d = sys.argv[1]
for n in "ABC":
    T = r.arm(d, ["%s_true_M1_s%d" % (n, s) for s in (1, 2)], 150, 50)
    for M in ((8, 16) if n == "A" else (8,)):
        X = r.arm(d, ["%s_share_M%d_s%d" % (n, M, s) for s in (1, 2)], 150, 50); v = np.exp(X[0] - T[0]); e = 2*v*np.sqrt(X[1] + T[1])
        print("net %s M %2d  share/flow: rolls %.3f +- %.3f, streaks %.3f +- %.3f;  times M: %.2f, %.2f" % (n, M, v[1], e[1], v[2], e[2], M*v[1], M*v[2]))
a, b = [r.arm(d, ["A_share_M%d_s%d" % (M, s) for s in (1, 2)], 150, 50) for M in (8, 16)]
for i, q in ((1, "rolls"), (2, "streaks")): print("net A, power of M from 8 to 16, %s: %.2f +- %.2f (a random push alone, damped: -1)" % (q, (b[0][i]-a[0][i])/np.log(2), 2*np.sqrt(a[1][i]+b[1][i])/np.log(2)))
