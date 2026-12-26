import numpy as np, glob, sys
def load(n): return dict(np.load(f't3h_{n}.npz'))
ref = load(sys.argv[1])
for n in sys.argv[2:]:
    z = load(n)
    for key, lab in (('h', 'h'), ('J', 'J')):
        if key == 'h':
            d = np.stack([np.abs(z[f'h{i}']-ref[f'h{i}'])/np.abs(ref[f'h{i}']) for i in range(3)])      # [t, case, f]
            print(n, 'H %.1e' % d[:, 0].max(), 'h(.5) %.1e' % d[:, 1].max(), 'h(2) %.1e' % d[:, 2].max(), 'by field', ' '.join('%.1e' % v for v in d.max((0, 1))), end='')
        else:
            d = np.abs(z['J']-ref['J'])/np.abs(ref['J'])
            print('  | J %.1e' % d.max(), ' '.join('%.1e' % v for v in d.max((0, 1))))
