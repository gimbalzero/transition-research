"""Screen-grade script of the card lent_from_above_v2.md.  From the repository root:

    python reports/turbmom_ops/ideas/round_2/cards/lent_from_above_v2.py

Every channel and pipe profile is solved through round_2/starter.py.  Channel 109 and 150 need the THTLAB files in data/sources/kasagi/
(ignored by git) and are skipped without them; only ratios are printed.  "F16" (screened equation with a fixed width) is the law handed in.
"""
import re
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

ROOT = str(Path(__file__).resolve().parents[5])
sys.path.insert(0, ROOT + "/reports/turbmom_ops/ideas/round_2")
from starter import AT, control, forced, solve  # noqa: E402


def I_circle(y,yp,R,beta):
    r,rp=R-y,R-yp; e=np.exp(-2*beta*yp/R)
    lo,hi=np.minimum(r,rp),np.maximum(r,rp)
    a=(lo/hi)**2*e; b=(r*rp/R**2)**2*e; c=(lo/hi)*(r*rp/R**2)*e
    f=lambda x:x/(1-x)
    return rp/(4*np.pi*r*r)*(f(a)-2*f(c)+f(b))
def I_plane(y,yp,beta):
    s=2*beta*yp; d=abs(y-yp); t=y+yp; m=(d+t)/2
    return (1/(4*np.pi))*(1/(2*d+s)-2/(d+t+s)+1/(2*t+s))

def ratio(y,yp,R,beta): return I_circle(y,yp,R,beta)/I_plane(y,yp,beta)


KAP=0.40
DZ=0.015
Z=np.arange(np.log(0.05),np.log(3e5),DZ); Y=np.exp(Z)
R_=Y[:,None]/Y[None,:]
K4=2*DZ*np.minimum(R_,1/R_)**4
Ka=DZ*np.minimum(R_,1/R_)**2      # coherent (amplitude) kernel, integral 1
_circ={}
def circ_matrix(R,beta=0.5):
    if R not in _circ:
        W=np.zeros_like(K4); j=Y<0.999*R; yy=np.minimum(Y,0.98*R)
        with np.errstate(all='ignore'):
            W[:,j]=ratio(yy[:,None],Y[None,j],R,beta)
        _circ[R]=K4*np.nan_to_num(W)
    return _circ[R]
N=0   # profiles computed
def law(form,A,geom=None,H=40.0,beta=0.5):
    """returns shear(y,tau,h); form: f9, amp, lot, band, wall, circ, int (power on nu_t), intlot, ctl"""
    def shear(yo,tauo,h):
        global N; N+=1
        g=geom
        tau=np.interp(Y,yo,tauo,right=0.0); tau[Y<yo[1]]=tauo[0]
        edge=yo[-1]; us=np.sqrt(np.abs(tauo).max())
        inside=Y<=edge
        tau=np.where(inside,tau,0)
        l0=KAP*Y*-np.expm1(-Y*us/A)
        def S_of(l,t): return 2*t/(1+np.sqrt(1+4*l*l*np.abs(t)))
        def S_nu(nt,t): return t/(1+nt)
        def nu0(l): s=S_of(l,1.0); return (1-s)/s
        if form=='ctl':
            return np.interp(yo,Y,np.where(inside,S_of(l0,tau),0))
        W=np.where(Y*us>H,1.0,0.0) if form in ('lot','intlot') else 1.0
        s0=S_nu(nu0(l0),1.0) if form in ('int','intlot') else S_of(l0,1.0)
        P0=KAP*Y*(1-s0)*s0
        M=K4
        if form=='amp': M=Ka; f0=M@np.sqrt(P0)
        elif form in ('tens','tensb') and g=='pipe': f0=K4@P0
        elif form in ('circ','bandc') and g=='pipe': f0=K4@P0; M=circ_matrix(edge,beta)
        else: f0=K4@(P0*W)
        s=np.where(inside,S_of(l0,tau),0)
        for it in range(6000):
            load=KAP*Y*(tau-s)*s/us
            if form=='amp': load=np.sqrt(np.maximum(load,0))
            load=load*W
            if g=='plane':
                m=(Y>edge)&(Y<2*edge)
                load=np.where(m,np.interp(2*edge-Y,Y,load,left=0),np.where(inside,load,0))
            elif g=='pipe': load=np.where(inside,load*(1 if form in ('circ','bandc','tens','tensb') else 1-Y/edge),0)
            else: load=np.where(inside,load,0)
            r=ring_solve(edge,load) if (form in ('tens','tensb') and g=='pipe') else M@load
            r=r/(f0*(us if form=='amp' else us**2))
            r=np.maximum(r,0)
            if form in ('band','bandc','tensb'):
                b=(Y*us>=10)&(Y*us<=40); r=np.full_like(Y,np.sum((r*f0)[b])/np.sum(f0[b]))
            if form=='wall':
                r=np.full_like(Y,np.sum(load/Y**4)/np.sum(P0/Y**4)/us**2) if True else r
            if form in ('int','intlot'): new=S_nu(nu0(l0)*r,tau) if us==1 else S_nu((l0*l0*np.abs(S_of(l0,us**2)))*r,tau)
            else: new=S_of(l0*r,tau)
            new=np.where(inside,new,0)
            err=np.max(np.abs(new-s)); s=0.5*(s+new)
            if err<1e-6: break
        shear.r=np.interp(yo,Y,r); shear.err=err
        return np.interp(yo,Y,s)
    return shear
_ring={}
def ring_solve(R,load):
    """(1/r) d/dz (r dPhi/dz) - 16 Phi = -16 load, z = ln y, r = R - y: the field equation in a pipe, no flux at the axis"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    if R not in _ring:
        m=Y<R; y=Y[m]; n=len(y); r=R-y
        face=np.maximum(R-np.exp(Z[:n]+DZ/2),0); face[-1]=0          # r on the upper face of each cell
        low=np.concatenate([[R],face[:-1]])
        vol=np.maximum(r,0.5*(low+face))
        up=face/(vol*DZ**2); dn=low/(vol*DZ**2)
        diag=-up-dn-16; diag[0]+=dn[0]*np.exp(-4*DZ)
        _ring[R]=(m,sl.splu(sp.diags([dn[1:],diag,up[:-1]],[-1,0,1]).tocsc()))
    m,lu=_ring[R]; out=np.zeros_like(Y); out[m]=lu.solve(-16*load[m]); out[~m]=out[m][-1]
    return out
# data
def files():
    d=ROOT+'/data/'
    def cum(y,S): return np.concatenate([[0],np.cumsum((S[1:]+S[:-1])/2*np.diff(y))])
    a=np.loadtxt(d+'wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat',comments='%')
    out={'c5186':('channel',5185.897,a[:,1],np.gradient(a[:,2],a[:,1]))}
    for n,k in (('c109',6),('c150',7)):
        try: L=open(d+f'sources/kasagi/CH12__PG.WL{k}').read().split('\n')
        except FileNotFoundError: print(n,'file absent, skipped'); continue
        i=next(i for i,l in enumerate(L) if re.match(r'# j +y/delta +y\+ +u_mean',l));rows=[]
        for l in L[i+1:]:
            t=l.split()
            if len(t)>3 and t[0].isdigit(): rows.append([float(v) for v in t])
            elif rows: break
        m=np.array(rows); out[n]=('channel',float(m[-1,2]),m[:,2],np.gradient(m[:,3],m[:,2]))
    for n,k in (('p181',180),('p361',360),('p550',550),('p1000',1000)):
        a=np.loadtxt(d+f'wall_budget_dns/pipe_el_khoury/pipe_{k}.dat'); out[n]=('pipe',float(a[-1,1]),a[:,1],-a[:,6])
    for n,k in (('pl252','0670'),('pl359','1000')):
        f=d+f'bl_dns/vel_{k}_dns.prof';a=np.loadtxt(f,comments='%')
        Re=float(re.search(r'Re_\{\\tau\}\s*=\s*([\d.]+)',open(f).read()).group(1))
        S=np.gradient(a[:,2],a[:,1]); out[n]=('plate',Re,a[:,1],S,S-a[:,6])
    for k,v in out.items():
        y,S=v[2],v[3]; R=v[1]; U=cum(y,S)
        ub=np.trapezoid(U*(R-y),y)*2/R**2 if v[0]=='pipe' else (np.interp(R,y,U) if v[0]=='plate' else np.trapezoid(U,y)/y[-1])
        out[k]=v+(float(ub),) if v[0]=='plate' else v+(None,float(ub))
    return out
C=files()

def run(name, form, A, **kw):
    v = C[name]
    flow, Re = v[0], v[1]
    f = law(form, A, geom={"channel": "plane", "pipe": "pipe", "plate": "free"}[flow], **kw)
    if flow == "plate":      # no solver for the plate in the starter: the same closure on the file's total stress
        y = Re * 1.6 * (np.expm1(6 * np.linspace(0, 1, 4000)) / np.expm1(6))
        S = f(y, np.clip(np.interp(y, v[2], v[4], right=0), 0, None), Re)
        U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
        ub = float(np.interp(Re, y, U))
    else:
        y, S, U, ub = solve(flow, Re, f)
    return dict(y=y, S=S, Ub=ub, ubd=v[5])


YB = np.geomspace(10, 40, 30)


def rise(a, b, yy=YB):
    return np.log(np.interp(yy, a["y"], a["S"]) / np.interp(yy, b["y"], b["S"]))


def fit(form):
    """secant on the bulk velocity of channel 5186, search kept inside 18 to 30"""
    a, b = 22.0, 24.0
    r = run("c5186", form, a)
    fa = r["Ub"] - r["ubd"]
    for _ in range(12):
        r = run("c5186", form, b)
        fb = r["Ub"] - r["ubd"]
        if abs(fb) < 2e-3:
            break
        a, fa, b = b, fb, min(max(b - fb * (b - a) / (fb - fa), 18.0), 30.0)
    return b, r


def main():
    rc = C["c5186"]
    sim = {"y": rc[2], "S": rc[3]}
    # tensb: handed in.  tens: height-by-height share, pipe by the field equation.  f9: first card (area weight).
    # circ: image problem in a circle.  int, intlot: share on the viscosity.  amp: coherent sources.  ctl: the law minus its idea.
    for form in ("tensb", "tens", "f9", "band", "circ", "bandc", "amp", "int", "intlot", "lot", "ctl"):
        A, ref = (29.3, run("c5186", "ctl", 29.3)) if form == "ctl" else fit(form)
        out = []
        for name, v in C.items():
            if name != "c5186":
                o = run(name, form, A)
                out.append(f"{name} {rise(o, ref).mean():+.3f}/{rise({'y': v[2], 'S': v[3]}, sim).mean():+.3f} Ub {100 * (o['Ub'] / o['ubd'] - 1):+.1f}%")
        print(f"{form:6s} A={A:.2f} | " + " ; ".join(out))
    y, S, U, ub = solve("channel", 5185.897, control())
    cref = {"y": y, "S": S}
    print("starter control(): " + " ".join(
        f"{n} {rise(dict(zip(('y', 'S'), solve(v[0], v[1], control())[:2])), cref).mean():+.3f}" for n, v in C.items() if v[0] != "plate" and n != "c5186"))
    for form, A in (("tensb", 29.3), ("f9", 23.85), ("ctl", 29.3)):
        ref = run("c5186", form, A)
        res = []
        for which in ("E1", "E2"):
            y, _, S = forced(which, law(form, A, geom="plane"))
            res.append(f"{which} {rise({'y': y, 'S': S}, ref).mean():+.3f}")
        y, _, S = forced("E3", law(form, A, geom="plane"))
        y0, S0, _, _ = solve("channel", 1400, law(form, A, geom="plane"))
        res.append("E3 y15 %+.3f y25 %+.3f" % tuple(rise({"y": y, "S": S}, {"y": y0, "S": S0}, np.array([15.0, 25.0]))))
        print("forced", form, " ".join(res))


def screened(L, A, geom):
    """F16: Phi - L^2 Phi'' = production loudness, L fixed in wall units, no flux at the wall; length = l0 Phi/Phi0"""
    def shear(yo, tauo, h):
        edge = h * 1.6 if geom == "free" else yo[-1]
        y = np.linspace(0, max(3000.0, 2 * edge + 20 * L), 12001)
        n, c = len(y), (L / y[1]) ** 2
        tau = np.where(y <= edge, np.interp(y, yo, tauo, right=0), 0)
        l0 = KAP * y * -np.expm1(-y / A)

        def split(length, t):
            return 2 * t / (1 + np.sqrt(1 + 4 * length**2 * np.abs(t)))

        m = sp.diags([np.full(n - 1, -c), np.full(n, 1 + 2 * c), np.full(n - 1, -c)], [-1, 0, 1]).tolil()
        m[0, 1] = m[-1, -2] = -2 * c
        lu = sl.splu(m.tocsc())
        s0 = split(l0, 1.0)
        f0 = lu.solve(KAP * y * (1 - s0) * s0)
        s = split(l0, tau) * (tau > 0)
        for _ in range(3000):
            load = KAP * y * (tau - s) * s
            mirror = (y > edge) & (y < 2 * edge) if geom == "plane" else np.zeros(n, bool)
            load = np.where(mirror, np.interp(2 * edge - y, y, load), np.where(y <= edge, load, 0))
            r = np.ones(n)
            r[1:] = np.clip(lu.solve(load)[1:] / np.maximum(f0[1:], 1e-30), 0, None)
            new = split(l0 * r, tau) * (tau > 0)
            if np.max(np.abs(new - s)) < 1e-6:
                break
            s = 0.5 * (s + new)
        return np.interp(yo, y, s)
    return shear


def run16(name, L, A):
    v = C[name]
    flow, Re = v[0], v[1]
    f = screened(L, A, {"channel": "plane", "pipe": "pipe", "plate": "free"}[flow])
    if flow == "plate":
        y = np.linspace(0, Re * 1.6, 4000)
        S = f(y, np.clip(np.interp(y, v[2], v[4], right=0), 0, None), Re)
        U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
        ub = float(np.interp(Re, y, U))
    else:
        y, S, U, ub = solve(flow, Re, f)
    return dict(y=y, S=S, Ub=ub, ubd=v[5])


def main16():
    rc = C["c5186"]
    for L in (25.0, 15.0, 40.0):
        a, b = 22.0, 26.0
        r = run16("c5186", L, a)
        fa = r["Ub"] - r["ubd"]
        for _ in range(12):
            r = run16("c5186", L, b)
            fb = r["Ub"] - r["ubd"]
            if abs(fb) < 3e-3:
                break
            a, fa, b = b, fb, min(max(b - fb * (b - a) / (fb - fa), 18.0), 30.0)
        out = []
        for name, v in C.items():
            if name != "c5186":
                o = run16(name, L, b)
                out.append(f"{name} {rise(o, r).mean():+.3f}/{rise({'y': v[2], 'S': v[3]}, {'y': rc[2], 'S': rc[3]}).mean():+.3f}"
                           f" Ub {100 * (o['Ub'] / o['ubd'] - 1):+.1f}%")
        print(f"F16 L={L:.0f} A={b:.2f} | " + " ; ".join(out))
        for name in ("c109", "p181"):
            def length(o, R):
                S = np.interp(AT, o["y"], o["S"])
                return np.sqrt(np.maximum(1 - AT / R - S, 0)) / S
            d = -np.log(length(run16(name, L, b), C[name][1]) / length(r, rc[1]))
            print(f"    {name} -ln l at y+ 5..40:", np.round(d, 2))


if __name__ == "__main__":
    main16()
    main()
