import sys, ast, json, time, numpy as np
sys.path.insert(0,'src'); sys.path.insert(0,'tools'); sys.path.insert(0,'validation')
import d81_k2c_run as K
from turbmom import flow3d_rans as FR
np.seterr(over="ignore", invalid="ignore")
name, N, nz, nsteps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
d = np.load(f'validation/turbmom_d81_k2c.ckpt/{name}.npz')
p = FR.RansParams(nx=1, ny=N+1, nz=nz, Lz=K.LZ["channel"], Re=K.PRE.ROWS["channel"][1], dt=0.005, model="rdt2",
                  c_qcr=None, nu_imp=float(d["nu_imp"]), hz_imp=True, flow="channel", Px=1.0)
S = FR.Solver(p)
st = {k[2:]: d[k].copy() for k in d.files if k.startswith("s_")}
s = FR.RState(st["v"], st["phi"], st["eta"], st["U"], st["W"], float(d["t"]), int(d["step"]),
              dict(ast.literal_eval(str(d["meta"]))), st.get("k"), st.get("om"))
y = S.y; print("loaded", name, "t", s.t, flush=True)
rows = []; t0 = time.time()
for n in range(nsteps):
    _, vel, A = S.gradients(s); T = S.kw_terms(s, vel, A)
    k0 = s.k.copy(); c = S.nclip_k
    S.step(s)
    if S.nclip_k > c:
        idx = np.argwhere((s.k == 0) & (k0 > 0))
        for i in idx:
            i = tuple(i); rows.append((y[i[0]], i[1], k0[i], T["k_adv"][i], T["k_dxz"][i], T["k_dyy"][i], T["pc"][i]*k0[i], -p.beta_s*k0[i]*s.om[i]))
print(f"{nsteps} steps in {time.time()-t0:.0f}s; clips {S.nclip_k}", flush=True)
h = np.array(rows)
if len(h):
    ay = np.abs(h[:,0]); print("|y| of clips: min %.4f median %.4f max %.4f" % (ay.min(), np.median(ay), ay.max()))
    print("hist |y| bins [0,.1,.5,.9,.99,.999,1]:", np.histogram(ay, [0,.1,.5,.9,.99,.999,1.0001])[0])
    print("k before: median %.3e max %.3e ; k max field %.3e" % (np.median(h[:,2]), h[:,2].max(), s.k.max()))
    for j, nm in zip(range(3,8), ["adv","dxz","dyy","P","dest"]): print(f"  {nm}: median {np.median(h[:,j]):+.3e}")
# where are k minima; min eigen of R/2k
kk = s.k[:,:,0]; j = np.unravel_index(np.argmin(np.where(kk>0, kk, np.inf)), kk.shape); print("smallest positive k at y", y[j[0]], "value", kk[j])
