# level a against level b, both extrapolated from the same two steps (nocap is second order)
import pickle, numpy as np
def get(level, t, capped):
    r = [pickle.load(open(f'g_{level}_1.0_{e}_{t}_{capped}.pkl', 'rb'))[0] for e in (0.025, 0.0125)]
    f = 1.0 if capped else 1/3
    return {tau: {k: np.array(r[1][tau][k])+f*(np.array(r[1][tau][k])-np.array(r[0][tau][k])) for k in ('GRG', 'h', 'share', 'left')} for tau in (0.5, 1.0, 2.0)}
for t in (0.1, 0.8, 1.5):
    for cap in (1, 0):
        a, b = get('a', t, cap), get('b', t, cap)
        for tau in (0.5, 1.0, 2.0):
            print(t, tau, cap, 'GRG rel', ' '.join('%.1e' % v for v in np.abs(a[tau]['GRG']-b[tau]['GRG'])/np.abs(b[tau]['GRG'])),
                  '| h rel', ' '.join('%.1e' % v for v in np.abs(a[tau]['h']-b[tau]['h'])/np.abs(b[tau]['h'])),
                  '| share a %.5f b %.5f' % (a[tau]['share'], b[tau]['share']))
