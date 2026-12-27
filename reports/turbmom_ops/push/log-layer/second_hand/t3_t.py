import time, numpy as np
from t3_h import *
init('a'); S = State(W['B']); sig = np.array(LEVELS['a']['sig'])
# symmetry of the state under the rules used to fill the circle
R = [S.R(t, True) for t in BASE_T]; F = full_circle(R, 16)
for m in (5, 9, 13): print('sym', m, abs(F[m]-S.R(m*np.pi/8, True)).max()/abs(F[m]).max())
print('interp', abs(np.einsum('m,mab->ab', trig_weights(0.8)[0], F)-S.R(0.8, True)).max())
t0 = time.time()
Ms = [march_A(S, t, R[m], sig, None)[1] for m, t in enumerate(BASE_T)]
np.save('tmp_M.npy', full_circle(Ms, 16).astype(np.complex64)); print('march', time.time()-t0)
P, w = partner_nodes(10, 5); print(len(w))
t0 = time.time(); h = chunk((0.0, P[::20], w[::20], 'tmp_M.npy')); print('per partner', (time.time()-t0)/len(P[::20]))
