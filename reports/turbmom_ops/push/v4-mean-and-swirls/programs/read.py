"""Time means after a start of t0, bars from blocks of 100 time units. E = energy per volume, all less that of the time-mean sin(y) flow."""
import sys, numpy as np
t0 = float(sys.argv[1])
for f in sys.argv[2:]:
    r = np.load(f)["rows"]; r = r[r[:,0] > t0]; nb = max(2, int(len(r)//100)); B = np.array_split(r, nb)
    A = np.array([b[:,1].mean() for b in B]); tot = np.array([(b[:,2]+b[:,3]).mean() for b in B]); C = np.array([b[:,3].mean() for b in B])
    se = lambda x: x.std(ddof=1)/np.sqrt(len(x))
    print("%-22s t %.0f-%.0f A %.3f +- %.3f  E %.3f +- %.3f  spread's energy %.3f +- %.3f  live %d..%d  swing of A in time %.3f, last fifth %.3f" % (
        f.split("/")[-1][:-4], t0, r[-1,0], A.mean(), se(A), tot.mean()-A.mean()**2/4, se(tot), C.mean(), se(C), r[:,4].min(), r[:,4].max(), r[:,1].std(), r[-len(r)//5:,1].std()))
