"""Block means of 100 units from t = 200, for the record.  python bar_parts.py ROWSDIR
Its first version (commit 48a048f23) also split the bar on d_E into parts. That was wrong: it took A and the total energy as independent (judge/v4_first_test_audit.md)."""
import sys, numpy as np
R = sys.argv[1] + "/"
print("block means of 100 units from t = 200: A then all energy")
for f in ["full_24_.053333_1","full_24_.053333_2","full_32_.053333_1","full_32_.053333_2","base_1","base_2","c8_1","c8_2","c16_1","c8_1_big","c8_1_half","c8_1_32"]:
    r = np.load(R + f + ".npz")["rows"]; r = r[r[:,0] > 200]; b = np.array([(q[:,1].mean(), (q[:,2]+q[:,3]).mean()) for q in np.array_split(r, len(r)//100)])
    print("%-18s A " % f + " ".join("%.3f" % x for x in b[:,0]) + "\n%-18s E " % "" + " ".join("%.3f" % x for x in b[:,1]))
