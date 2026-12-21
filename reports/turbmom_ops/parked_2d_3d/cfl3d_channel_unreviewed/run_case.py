#!/usr/bin/env python3
"""run_case.py model row level [--mach M] [--cfl C] [--tag T] [--chunk N] [--maxit N] [--nj NJ]
Runs CFL3D in chunks with restarts until density residual <= 1e-12 (log10 <= -12) or the U_b drift is
< 1e-7 relative per 1000 iterations over a chunk (and a final chunk of the same size confirms it)."""
import os, sys, time, json, argparse, subprocess, shutil
os.environ['OMP_NUM_THREADS'] = '1'
ap = argparse.ArgumentParser()
ap.add_argument('model'); ap.add_argument('row', type=int); ap.add_argument('level', type=int)
ap.add_argument('--mach', type=float, default=0.05); ap.add_argument('--cfl', type=float, default=None)
ap.add_argument('--tag', default=''); ap.add_argument('--chunk', type=int, default=25000)
ap.add_argument('--maxit', type=int, default=800000); ap.add_argument('--nj', type=int, default=9)
ap.add_argument('--strict', action='store_true'); ap.add_argument('--maxhours', type=float, default=6.0); ap.add_argument('--keys', default='')
ap.add_argument('--root', default='/tmp/claude-0/s/755704392552/scratchpad/cfl3d_chan/runs')
a = ap.parse_args()
if a.cfl is None: a.cfl = {'sa': 20.0, 'sst': 20.0, 'w06': 10.0}[a.model]
os.environ['NJ'] = str(a.nj)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mkturb, ub
BIN = '/tmp/claude-0/s/755704392552/scratchpad/cfl3d_bf/bin/cfl3d_seq_orig'
d = os.path.join(a.root, f'{a.model}_{a.row}_G{a.level}{a.tag}')
os.makedirs(d, exist_ok=True)
nretry = 0; hist = []; it = 0; t0 = time.time(); prev = None
chunk = a.chunk
status = 'maxit'
while it < a.maxit:
    mkturb.write_case(d, a.model, a.row, a.level, mach=a.mach, cfl=a.cfl, ncyc=chunk,
                      irest=(0 if it == 0 else 1), extra_keys=a.keys)
    tc = time.time()
    with open(os.path.join(d, 'stdout.log'), 'w') as so:
        subprocess.run([BIN], stdin=subprocess.DEVNULL, stdout=so, stderr=subprocess.STDOUT, cwd=d)
    it += chunk
    if (not os.path.exists(os.path.join(d, 'cfl3d.res'))) or ('NaN' in open(os.path.join(d, 'cfl3d.error')).read() if os.path.exists(os.path.join(d, 'cfl3d.error')) else False):
        if a.cfl > 2.0 and nretry < 3:
            nretry += 1; a.cfl /= 2.0; it = 0; hist = []; prev = None
            for f in os.listdir(d):
                if f.startswith('cfl3d.res') or f in ('restart.bin', 'cfl3d.error'): os.remove(os.path.join(d, f))
            print('RETRY with cfl', a.cfl, flush=True); continue
        status = 'failed'; break
    lines = [l for l in open(os.path.join(d, 'cfl3d.res')) if not l.startswith('#')]
    lres = float(lines[-1].split()[1]) if lines else float('nan')
    # worst residual over the chunk's last 10%
    r = ub.analyse(d)
    rec = dict(it=it, Ub=r['Ub'], Ubp=r['Ubp'], Ubp_mass=r['Ubp_mass'], lres=lres, rho_mean=r['rho_mean'],
               wall_s=time.time() - t0, chunk_s=time.time() - tc)
    if prev is not None:
        rec['drift_per_1000'] = (r['Ub'] - prev) / r['Ub'] / (chunk / 1000.0)
    prev = r['Ub']
    hist.append(rec)
    json.dump(hist, open(os.path.join(d, 'hist.json'), 'w'), indent=1)
    print(f"{d} it {it} Ubp {r['Ubp']:.8f} lres {lres:.3f} drift {rec.get('drift_per_1000', float('nan')):.2e} t {rec['wall_s']:.0f}s", flush=True)
    rec['tauw_over_FH'] = r.get('tauw_over_FH')
    if (not a.strict) and lres <= -12.0 and abs(rec.get('drift_per_1000', 1.0)) < 5e-6:
        status = 'residual'; break
    if abs(rec.get('drift_per_1000', 1.0)) < 1e-7 and len(hist) >= 3:
        status = 'drift'; break
    if time.time() - t0 > a.maxhours * 3600:
        status = 'timeout'; break
json.dump(dict(status=status, cfl_used=a.cfl, nretry=nretry, final=hist[-1] if hist else None, meta=json.load(open(os.path.join(d, 'meta.json')))),
          open(os.path.join(d, 'final.json'), 'w'), indent=1)
import numpy as np
try:
    r = ub.analyse(d); m_ = json.load(open(os.path.join(d, 'meta.json')))
    g = ub.records(d + '/chan.p3dbin'); dd = np.frombuffer(g[2], '<f8'); n = 2 * m_['nj'] * m_['nk']
    z = dd[2*n:3*n].reshape(m_['nk'], m_['nj'], 2)[:, 0, 0]
    json.dump({k: float(v) for k, v in r.items()}, open(os.path.join(d, 'final_analysis.json'), 'w'), indent=1)
except Exception as e:
    print('analysis failed', e)
for f in ([] if os.environ.get('KEEP') else os.listdir(d)):
    if f.startswith('cfl3d.res.') or f in ('restart.bin', 'plot3dq.bin', 'plot3dg.bin', 'cfl3d.res', 'cfl3d.out', 'cfl3d.out15', 'cfl3d.out20', 'cfl3d.turres', 'cfl3d.subit_res', 'cfl3d.subit_turres', 'ovrlp.bin', 'patch.bin', 'cfl3d.blomax', 'cfl3d.dynamic_patch', 'cfl3d.alpha', 'aesurf.dat', 'genforce.dat'):
        try: os.remove(os.path.join(d, f))
        except Exception: pass
print('DONE', d, status, hist[-1] if hist else None, flush=True)
