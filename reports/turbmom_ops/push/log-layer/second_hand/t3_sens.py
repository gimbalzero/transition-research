# one-at-a-time changes of the partner sum at fixed level-a partner state: <f,h f> at t = 0.1
import sys, numpy as np, t3_h
from t3_h import *
base = LEVELS['a']
sig = [0.01, 0.05, 0.5, 2.0]
variants = dict(ref=dict(nth=10, nr=5), th=dict(nth=18, nr=5), rad=dict(nth=10, nr=9))
S = State(Basis(16)); b = S.test(0.1)[0]
ref = None
for name, v in variants.items():
    LEVELS['x'] = dict(base, sig=sig, **v)
    t3_h.W.clear(); init('x')
    P, w = partner_nodes(LEVELS['x']['nth'], LEVELS['x']['nr'])
    h = chunk((0.1, P, w, 'h_a_1.0_M.npy'))
    val = np.array([[(b[:, i].conj()@h[s]@b[:, i]).real for i in range(4)] for s in range(4)])
    ref = val if ref is None else ref
    print(name, len(w), 'max rel change by sigma', ['%.1e' % x for x in (abs(val-ref)/abs(ref)).max(1)], flush=True)
    np.save(f'sens_{name}.npy', val)
