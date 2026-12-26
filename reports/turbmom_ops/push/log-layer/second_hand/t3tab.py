# usage: t3tab.py level : values at step eta -> 0 (from the two finest) and the step error of the finest
import sys, pickle, numpy as np
ETA = (0.025, 0.0125, 0.00625)
def get(level, t, capped):
    r = [pickle.load(open(f'g_{level}_1.0_{e}_{t}_{capped}.pkl', 'rb'))[0] for e in ETA]
    out = {}
    for tau in (0.5, 1.0, 2.0):
        d = {}
        for key in ('GRG', 'h', 'share', 'left'):
            v = [np.array(x[tau][key]) for x in r]
            ex = 2*v[2]-v[1]
            d[key] = ex
            d[key+'_step'] = ex-v[2]
            d[key+'_order'] = np.abs(v[1]-v[0])/np.maximum(np.abs(v[2]-v[1]), 1e-300)
        out[tau] = d
    return out
if __name__ == '__main__':
    level = sys.argv[1]
    for t in (0.1, 0.8, 1.5):
        c, n = get(level, t, 1), get(level, t, 0)
        for tau in (0.5, 1.0, 2.0):
            print(t, tau, 'GRG', ' '.join(f'{z.real:+.5g}{z.imag:+.3g}i' if i > 3 else f'{z.real:.5g}' for i, z in enumerate(c[tau]['GRG'])))
            print(t, tau, 'nocap', ' '.join(f'{z.real:+.5g}{z.imag:+.3g}i' if i > 3 else f'{z.real:.5g}' for i, z in enumerate(n[tau]['GRG'])))
            print(t, tau, 'h', ' '.join(f'{v:.5g}' for v in c[tau]['h']), 'share', f"{float(c[tau]['share']):.5g}", 'left', f"{float(c[tau]['left']):.3g}",
                  '| step err of finest: GRG %.1e share %.1e' % (np.max(np.abs(c[tau]['GRG_step'])/np.abs(c[tau]['GRG'])), abs(c[tau]['share_step']/c[tau]['share'])))
