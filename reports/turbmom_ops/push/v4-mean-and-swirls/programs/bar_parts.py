"""Where the bar on d_E comes from, and what going on to 2000 can do to it; block means for the record.  python bar_parts.py RUNDIR"""
import sys, io, contextlib, numpy as np
R = sys.argv[1] + "/"
def blk(f):
    r = np.load(R + f + ".npz")["rows"]; r = r[r[:,0] > 200]
    return np.array([(b[:,1].mean(), (b[:,2]+b[:,3]).mean()) for b in np.array_split(r, len(r)//100)])
se = lambda x: x.std(ddof=1)/np.sqrt(len(x))
def pool(names):
    b = np.vstack([blk(f) for f in names]); A, E = b[:,0], b[:,1]
    return E.mean()-A.mean()**2/4, np.hypot(se(E), A.mean()*se(A)/2)
F = pool(["full_24_.053333_1", "full_24_.053333_2"]); C = pool(["c8_1", "c8_2", "c16_1", "c8_1_big"])
own, true = 2*C[1]/F[0], 2*C[0]*F[1]/F[0]**2
print("bar on d_E %.4f = squares of: candidate's part %.4f, full flow's part %.4f; allowed .05" % (np.hypot(own, true), own, true))
print("with candidate runs of endless length: %.4f. Under .05 only if the candidate's E falls from %.3f to below %.3f" % (true, C[0], .05*F[0]**2/2/F[1]))
print("candidate runs to 2000 (18 blocks for 8): about %.4f" % np.hypot(own*(8/18)**.5, true))
print("\nblock means of 100 units from t = 200: A then all energy")
for f in ["full_24_.053333_1","full_24_.053333_2","full_32_.053333_1","full_32_.053333_2","base_1","base_2","c8_1","c8_2","c16_1","c8_1_big","c8_1_half","c8_1_32"]:
    b = blk(f); print("%-18s A " % f + " ".join("%.3f" % x for x in b[:,0]) + "\n%-18s E " % "" + " ".join("%.3f" % x for x in b[:,1]))
