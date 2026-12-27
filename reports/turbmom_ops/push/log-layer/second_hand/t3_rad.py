# which radial piece is unresolved: h(t=0.1) summed over one angle set, per patch and per radial interval
import sys, numpy as np, t3_h
from t3_h import *
LEVELS['x'] = dict(LEVELS['a'], sig=[0.01, 0.5, 2.0]); init('x')
S = State(Basis(16)); b = S.test(0.1)[0]
def run(**kw):
    P, W_ = partner_nodes(**kw)
    h = chunk((0.1, P, W_, 'h_a_1.0_M.npy'))
    return len(W_), np.array([[(b[:, i].conj()@h[s]@b[:, i]).real for i in range(4)] for s in range(3)])
ref = None
for name, kw in eval(sys.argv[1]):
    n, v = run(**kw)
    ref = v if ref is None else ref
    np.save(f'rad_{name}.npy', v)
    print(name, n, ['%.1e' % x for x in (abs(v-ref)/abs(ref)).max(1)], flush=True)
