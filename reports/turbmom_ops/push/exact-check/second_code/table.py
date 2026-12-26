import glob, pickle, numpy as np, re
for reading in ('derived', 'page'):
    for M in (1, 0):
        print('=====', reading, 'M', M)
        res = {}
        for f in glob.glob('N*_%s_d*_T6_M%d.pkl' % (reading, M)):
            N, d = re.match(r'N(\d+)_\w+?_d([\d.]+)_T', f).groups()
            r = pickle.load(open(f, 'rb'))
            T, B = r['snap'][max(r['snap'])]
            res[(int(N), float(d))] = np.concatenate([T[[6, 4, 7]], B.real, r['mom'], [r['h11'][0.1]]])
        names = 'T10 T01 T11 B-.9 B-.7 B-.5 B-.3 B-.1 wm1 wm3 m1 m3 h0.1'.split()
        for k in sorted(res, key=lambda k: (k[0], -k[1])):
            print('%2d %-8g' % k, ' '.join('%9.6f' % x for x in res[k]))
        # Richardson in the step at N=14, then the basis change at d=0.005
        a, b, c = (res[(14, d)] for d in (0.005, 0.0025, 0.00125))
        r1 = 2*c - b; r0 = 2*b - a
        ex = (4*r1 - r0)/3
        print('names      ', ' '.join('%9s' % x for x in names))
        print('extrap d->0', ' '.join('%9.6f' % x for x in ex))
        print('|c-extrap| ', ' '.join('%9.1e' % x for x in abs(c-ex)))
        print('|R1-R0|    ', ' '.join('%9.1e' % x for x in abs(r1-r0)))
        print('N18-N14    ', ' '.join('%9.1e' % x for x in (res[(18, 0.005)]-res[(14, 0.005)])))
        print('N14-N10    ', ' '.join('%9.1e' % x for x in (res[(14, 0.005)]-res[(10, 0.005)])))
        r = pickle.load(open('N14_%s_d0.00125_T6_M%d.pkl' % (reading, M), 'rb'))
        T, B = r['snap'][max(r['snap'])]
        print('all 8 T', np.round(T, 6), 'sum', T.sum(), 'Bmax', r['Bmax'], 'odd', r['odd'], 'h11', r['h11'])
        print('waves', [(m, n) for m in (-1,0,1) for n in (-1,0,1) if (m,n)!=(0,0)], 'cert', r['cert'])
    # M counts
    for d in (0.01, 0.005, 0.0025, 0.00125):
        r = pickle.load(open('N14_%s_d%g_T6_M1.pkl' % (reading, d), 'rb'))
        for t, v in r['M'].items():
            lit = [int((e < 1-1e-4).sum()) for e, _, _ in v]
            rates = [(1-e)/dd for e, _, dd in v]
            print(reading, 'd0', d, 'tau', t, 'step', v[0][2], 'literal', lit, 'rate>1e-3', [int((x > 1e-3).sum()) for x in rates], 'min nonzero rate %.3g' % min(x[x > 1e-3].min() for x in rates if (x > 1e-3).any()) if any((x > 1e-3).any() for x in rates) else '')
            if d == 0.00125:
                for i, x in enumerate(rates):
                    print('     wave', i, 'rates', np.round(x[x > 1e-6], 4))
