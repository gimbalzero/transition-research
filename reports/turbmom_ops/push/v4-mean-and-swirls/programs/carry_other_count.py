"""The same lines with the other way of counting: the pressure that answers b's shear counted with production. Written after the audit asked; description.
python carry_other_count.py FULL1,FULL2 BASE1,BASE2"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carry_read import load, jack, word, NAMES
def move(X): X = X.copy(); X[:, 1] += X[:, 3]; X[:, 3] = 0; return X       # column 0 is S, 1 production, 3 pressure answering b
v, e = jack(*(move(load(a, 100)) for a in sys.argv[1:3]))
for i, n in enumerate(NAMES[:7]): print("  %-36s %+.3f +- %.3f" % (n, v[i], e[i]))
print("  word here:", word(v, e), "" if max(e[4:7]) <= .1 else "(but a bar on a share is over .1: unconverged)")
