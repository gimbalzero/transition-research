"""ub.py: bulk quantities from a CFL3D restart.bin of the channel (half channel, nj cells x 1 i cell)."""
import sys, json, struct, numpy as np
def records(fn):
    b = open(fn, 'rb').read(); o = 0; out = []
    while o < len(b):
        n = struct.unpack('i', b[o:o+4])[0]; out.append(b[o+4:o+4+n]); o += n + 8
    return out
def analyse(d):
    m = json.load(open(d + '/meta.json')); nk, nj = m['nk'], m['nj']
    g = records(d + '/chan.p3dbin'); dd = np.frombuffer(g[2], '<f8'); n = 2 * nj * nk
    z = dd[2*n:3*n].reshape(nk, nj, 2)[:, 0, 0]; dz = np.diff(z); zc = 0.5 * (z[1:] + z[:-1])
    r = records(d + '/restart.bin'); nq = (nj - 1) * (nk - 1) * 5 * 8
    q = None
    for rec in r:
        if len(rec) == nq: q = np.frombuffer(rec, '<f8').reshape(5, 1, nk - 1, nj - 1)
    rho, u, w, p = q[0, 0], q[1, 0], q[3, 0], q[4, 0]
    rh = rho.mean(axis=1); ux = u.mean(axis=1); pm = p.mean(axis=1)
    H = 1.0
    Ub_vol = (ux * dz).sum() / H
    Ub_mass = (rh * ux * dz).sum() / (rh * dz).sum()
    rhom = (rh * dz).sum() / H
    gam = 1.4
    rho_w = gam * pm[0]   # wall T = T_inf (T nondim = gam p/rho = 1 at wall)
    ut = np.sqrt(m['force'] * H)  # nominal, rho_ref=1
    out = dict(Ub=Ub_vol, Ub_mass=Ub_mass, rho_mean=rhom, rho_w_est=rho_w, jspread=float(np.abs(u - u[:, [0]]).max()),
               Ubp=Ub_vol / ut, Ubp_mass=Ub_mass / ut, Mb=Ub_vol,
               ut_nom=ut, wmax=float(np.abs(w).max()))
    # centre-line (cell next to symmetry plane) velocity
    out['Uc'] = float(ux[-1]); out['Ucp'] = out['Uc'] / ut
    # wall shear from CFL3D's own wall Cf (prout), tau = Cf*0.5*Mach^2 ; ratio to F*H (steady-state momentum balance)
    try:
        cf = []
        flag = False
        for line in open(d + '/cfl3d.prout'):
            if 'Cfx' in line: flag = True; continue
            t = line.split()
            if flag and len(t) >= 13:
                cf.append(float(t[9]))
        cfm = float(np.mean(cf[1:-1])) if len(cf) > 3 else float('nan')
        out['tauw_over_FH'] = cfm * 0.5 * m['mach'] ** 2 / (m['force'] * H)
    except Exception as e:
        out['tauw_over_FH'] = float('nan')
    return out
if __name__ == '__main__':
    print(json.dumps(analyse(sys.argv[1]), indent=1))
