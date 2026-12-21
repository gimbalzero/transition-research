#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, '/tmp/claude-0/s/755704392552/scratchpad/cfl3d_chan')
import mkturb
root = '/tmp/claude-0/s/755704392552/scratchpad/cfl3d_chan/runs'
names = {'sa': 'S-A (ivisc 5)', 'sst': 'SST-Vm (ivisc 7)', 'w06': 'Wilcox k-omega 2006-klim (ivisc 6, i_wilcox06 1)'}
def get(m, row, g, tag=''):
    f = f'{root}/{m}_{row}_G{g}{tag}/final.json'
    if not os.path.exists(f): return None
    return json.load(open(f))
out = []
for m in ('sa', 'sst', 'w06'):
    out.append(f'\n### {names[m]}\n')
    out.append('| Re_tau | centre Ub+ | G1 | G2 | G3 | G4 | G5 | change G1>2 | G2>3 | G3>4 | G4>5 | err vs centre (finest, grid) | status of finest |')
    out.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for row in (186, 547, 934, 2004, 4179):
        retau, ctr = mkturb.ROWS[row]
        vals = []; fin = []
        for g in range(1, 6):
            r = get(m, row, g)
            vals.append(r['final']['Ubp'] if r and r.get('final') else None)
            fin.append(r)
        cells = ['%.4f' % v if v is not None else 'not run' for v in vals]
        ch = []
        for i in range(4):
            if vals[i] is not None and vals[i+1] is not None:
                ch.append('%+.3f%%' % (100 * (vals[i+1] / vals[i] - 1)))
            else: ch.append('-')
        last = max([i for i, v in enumerate(vals) if v is not None], default=None)
        if last is None: continue
        err = '%+.2f%% (G%d)' % (100 * (vals[last] / ctr - 1), last + 1)
        f = fin[last]['final']
        stat = '%s, log10 res %.2f, drift %.1e/1000 it, %d it' % (fin[last]['status'], f['lres'], f.get('drift_per_1000') or float('nan'), f['it'])
        out.append(f'| {retau:g} | {ctr:.4f} | ' + ' | '.join(cells) + ' | ' + ' | '.join(ch) + f' | {err} | {stat} |')
print('\n'.join(out))
