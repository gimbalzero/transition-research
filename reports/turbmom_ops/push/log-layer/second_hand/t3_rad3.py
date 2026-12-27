# base partner sum of level a against cheaper angles/radii and a longer height grid
import numpy as np, t3_h
from t3_h import *
S = State(Basis(16)); b = S.test(0.1)[0]
def run(q, **lv):
    LEVELS['x'] = dict(LEVELS['a'], sig=[0.01, 0.5, 2.0], **lv); t3_h.W.clear(); init('x')
    P, W_ = partner_nodes(**q)
    h = chunk((0.1, P, W_, 'h_a_1.0_M.npy'))
    return len(W_), np.array([[(b[:, i].conj()@h[s]@b[:, i]).real for i in range(4)] for s in range(3)])
ref = np.load('rad_fine.npy')
for name, q, lv in (('n8-4-3', dict(nth=8, nr=4, nl=3), {}), ('n8-4-3 u0=-13 y8', dict(nth=8, nr=4, nl=3), dict(u0=-13.0, yn=8, yf=1.2))):
    n, v = run(q, **lv)
    print(name, n, ['%.1e' % x for x in (abs(v-ref)/abs(ref)).max(1)], flush=True)
    np.save(f'rad3_{n}_{len(lv)}.npy', v)
