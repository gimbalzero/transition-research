import sys, re
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator
R = Path('/home/user/transition-research'); sys.path.insert(0, str(R/'tools'))
from b1d_row_guard import RowGuard
D = R/'data'
KAP, P, Q, AV = 0.401, 0.639, 0.352, 25.2

def lm5():
    m = np.loadtxt(D/'wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat', comments='%')
    f = np.loadtxt(D/'wall_budget_dns/channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat', comments='%')
    y, U, S = m[:, 1], m[:, 2], m[:, 3]
    return dict(Re=y[-1]/m[-1, 0], y=y, U=U, S=S, uv=-f[:, 5])

def iwa(n):
    L = open(D/f'sources/kasagi/CH12__PG.WL{n}', errors='replace').read().split('\n')
    head = '\n'.join(l for l in L if l.startswith('#'))
    Re = float(re.search(r'Re_tau = delta\*u_tau/nu = *([\d.]+)', head).group(1))
    Rem = float(re.search(r'Re_m = 2\*delta\*Um/nu = *([\d.]+)', head).group(1))
    blocks, sec = {}, None
    for l in L:
        if l.startswith('#'):
            if re.match(r'# *(\d+(\.\d+)* |Budget for)', l): sec = l
        elif l.strip():
            blocks.setdefault(sec, []).append([float(x) for x in l.split()])
    rows = next(v for k, v in blocks.items() if k and '4.1.1 Mean' in k)
    mean = np.array([r for r in rows if len(r) == 10]); ex = np.array([r for r in rows if len(r) == 5])
    return dict(Re=Re, Rem=Rem, y=mean[:, 2], U=mean[:, 3], uv=ex[:, 3], S=ex[:, 4])

def ub(d):
    y, U = d['y'], d['U']
    if y[0] > 0: y, U = np.r_[0, y], np.r_[0, U]
    k = y <= d['Re']*1.0001
    return np.trapezoid(U[k], y[k])/y[k][-1]

def Gdata(d, how='ln'):
    y, U = d['y'], d['U']; k = y > 0; y, U = y[k], U[k]
    if how == 'ln': u40 = np.interp(np.log(40), np.log(y), U)
    elif how == 'lin': u40 = np.interp(40, y, U)
    else: u40 = float(PchipInterpolator(np.log(y), U)(np.log(40)))
    return U[-1] - u40

def lprof(d, mode):
    y, S = d['y'], d['S']
    k = y > 0; y, S = y[k], S[k]
    uv = d['uv'][k] if mode == 'meas' else 1 - y/d['Re'] - S
    l = np.sqrt(np.clip(uv, 0, None))/np.maximum(S, 1e-12)
    bad = y > 0.95*d['Re']; l[bad] = l[~bad][-1]
    return np.r_[0, y], np.r_[0, l]

# laws: f(y, Re) -> l+ ; kinks(Re)
class Law:
    def __init__(self, f, kinks=None, Sfac=None):
        self.f, self.kinks, self.Sfac = f, kinks or (lambda Re: []), Sfac

def tau(y, Re): return np.clip(1 - y/Re, 0, None)

def v1(A):
    return Law(lambda y, Re: -np.expm1(-y*np.sqrt(tau(y, Re))/A)*KAP*y*np.minimum(tau(y, Re), 1)**P)

def cardR(A):   # edda_1/lib.py form, plane
    cache = {}
    def ye(Re):
        if Re not in cache:
            g = lambda y: y*np.sqrt(tau(y, Re))
            ys = np.linspace(0, min(Re, 2000), 200001); gv = g(ys)
            if gv.max() <= A: cache[Re] = ys[np.argmax(gv)]
            else:
                i = np.argmax(gv >= A); cache[Re] = brentq(lambda y: g(y) - A, ys[i-1], ys[i])
        return cache[Re]
    def f(y, Re):
        ts = tau(np.maximum(y, ye(Re)), Re)
        return KAP*y*np.minimum(ts, 1)**P*(1 - np.exp(-y*np.sqrt(ts)/A))
    return Law(f, lambda Re: [ye(Re)])

T = lm5()
y5, L5 = lprof(T, 'bal'); Re5 = T['Re']
def Lin(y): return np.interp(y, y5, L5)
def lam5(eta): return np.interp(eta*Re5, y5, L5)/Re5
def nik(eta): return 0.14 - 0.08*(1-eta)**2 - 0.06*(1-eta)**4
def N1(c): return Law(lambda y, Re: np.minimum(Lin(y), c*Re*lam5(y/Re)))
def N2(c): return Law(lambda y, Re: np.minimum(Lin(y), c*Re*nik(np.clip(y/Re, 0, 1))))
def N3(A): return Law(lambda y, Re: KAP*y*(1 - np.exp(-y/A))*tau(y, Re)**P)

def M(A): return Law(lambda y, Re: Re*nik(np.clip(y/Re, 0, 1))*(1 - np.exp(-y/A)))

def own(d, mode='meas', Sfac=None, eps=0.0):
    y0, l0 = lprof(d, mode)
    def f(y, Re):
        l = np.interp(y*d['Re']/Re, y0, l0)
        s = np.clip((y/Re - 0.15)/0.2, 0, 1); s = s*s*(3 - 2*s)
        return l*(1 + eps*s)
    return Law(f, Sfac=Sfac)

# ---- solver; every call of bulk() and G() is inside a guard block
GL = np.polynomial.legendre.leggauss(8)
class Run:
    def __init__(self, name, W):
        self.log = open(f'{W}/guard_{name}.log', 'w', buffering=1)
        self.g = RowGuard('runa', log=lambda s: self.log.write(s+'\n'))

    def S(self, law, y, Re, method):
        l = law.f(y, Re); t = 1 - y/Re
        if method == 'A':
            S = 2*t/(1 + np.sqrt(1 + 4*l*l*t))
        else:
            lo, hi = np.zeros_like(t), t.copy()
            for _ in range(60):
                mid = (lo+hi)/2; over = mid + (l*mid)**2 > t
                hi = np.where(over, mid, hi); lo = np.where(over, lo, mid)
            S = (lo+hi)/2
        if law.Sfac: S = S*np.where((y >= 10) & (y <= 40), law.Sfac, 1.0)
        return S

    def quad(self, law, Re, method, res, a0, weight):
        ks = [k for k in list(law.kinks(Re)) + [40.0] + ([10.0] if law.Sfac else []) if a0 < k < Re]
        pts = np.unique(np.r_[a0, ks, Re]); tot = 0.0
        for a, b in zip(pts[:-1], pts[1:]):
            if method == 'A':
                e = np.linspace(np.log1p(a), np.log1p(b), 60*res+1); h = np.diff(e)/2
                z = ((e[:-1]+e[1:])/2)[:, None] + h[:, None]*GL[0][None, :]
                y = np.expm1(z)
                tot += np.sum(h[:, None]*GL[1][None, :]*np.exp(z)*self.S(law, y, Re, 'A')*weight(y))
            else:
                z = np.linspace(np.log1p(a), np.log1p(b), 6000*res+1); y = np.expm1(z)
                y[0] = a + 1e-9*(b-a); y[-1] = b - 1e-9*(b-a)
                tot += np.trapezoid(self.S(law, y, Re, 'B')*weight(y), y)
        return tot

    def bulk(self, law, Re, label, method='A', res=1):
        with self.g.solve('plane', Re_tau=float(Re), Re_b=float(label)) as s:
            u = self.quad(law, Re, method, res, 0.0, lambda y: 1 - y/Re)
            s.result(Re_b=float(Re*u))
        return u

    def G(self, law, Re, label, method='A', res=1):
        with self.g.solve('plane', Re_tau=float(Re), Re_b=float(label)) as s:
            G = self.quad(law, Re, method, res, 40.0, lambda y: 1.0)
            u = self.quad(law, Re, 'A', 1, 0.0, lambda y: 1 - y/Re)   # the law's own bulk number, for the guard
            s.result(Re_b=float(Re*u))
        return G

    def friction(self, law, d, method='A', res=1):
        """C_f model/C_f data - 1 (%) at the data's Re_b"""
        ubd = ub(d); Rd = d['Re']; target = Rd*ubd; last = {}
        def g(Re):
            u = self.bulk(law, Re, target, method, res); last[Re] = u
            return Re*u/target - 1
        r0, r1 = Rd, Rd*1.015; g0, g1 = g(r0), g(r1)
        for _ in range(25):
            if abs(g1) < 1e-8: break
            r0, r1, g0 = r1, r1 - g1*(r1-r0)/(g1-g0), g1; g1 = g(r1)
        assert abs(g1) < 1e-6, (g1,)
        return 100*((ubd/last[r1])**2 - 1)

    def fit(self, make, lo, hi, target=None):
        target = target or ub(T)
        return brentq(lambda c: self.bulk(make(c), Re5, Re5*target)/target - 1, lo, hi, xtol=1e-7)
