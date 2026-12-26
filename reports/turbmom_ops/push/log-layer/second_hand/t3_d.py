# h(t, sigma) directly at the asked directions from the converged partner state.  usage: t3_d.py level strength
import os, sys, time, numpy as np
from multiprocessing import Pool
from t3_h import *
ASK_T = [0.1, 0.8, 1.5]
level, strength = sys.argv[1], float(sys.argv[2])
L = LEVELS[level]; init(level); S = State(W['B']); sig = np.array(L['sig'])
tag = f'h_{level}_{strength}'
z = np.load(tag+'.npz'); h = z['h']
Ms = [march_A(S, t, S.R(t, True, strength), sig, h[m])[1] for m, t in enumerate(BASE_T)]
np.save(tag+'_M.npy', full_circle(Ms, L['N']).astype(np.complex64))
with Pool(2, initializer=init, initargs=(level,)) as pool:
    t0 = time.time()
    hd = []
    for k, t in enumerate(ASK_T):                       # saved direction by direction
        part = f'{tag}_direct{k}.npy'
        if not os.path.exists(part):
            np.save(part, h_sweep(pool, level, [t], tag+'_M.npy', 2)[0][0])
        hd.append(np.load(part)); print('direct h done', t, time.time()-t0, flush=True)
    hd = np.stack(hd)
full = full_circle(list(h), L['N'])
hi = np.einsum('km,msab->ksab', trig_weights(ASK_T), full)
print('direct vs interpolated-from-5-directions h (includes the fixed-point residual)', [float(np.abs(hd[k]-hi[k]).max()/np.abs(hd[k]).max()) for k in range(3)], 'sec', time.time()-t0)
np.savez(f'hd_{level}_{strength}.npz', h=hd, sig=sig)
