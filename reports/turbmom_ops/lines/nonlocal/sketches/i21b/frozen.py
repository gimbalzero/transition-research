"""I21b frozen-mean-field transport solver (SCREEN-GRADE). Declared in ../../STATE.md ("I21b declared").
Wall-following grid (xi = x, eta = height above the bottom boundary y_b(x)); measured U, V frozen; SA or k-omega 2006
solved by implicit pseudo-time iteration (first-order upwind convection, central cross-layer diffusion)."""
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import spsolve

BS, B0, AL, SGS, SGW, SGD, CLIM = 0.09, 0.0708, 13 / 25, 0.6, 0.5, 1 / 8, 7 / 8
CB1, CB2, SIG, KAP, CV1, CW2, CW3 = 0.1355, 0.622, 2 / 3, 0.41, 7.1, 0.3, 2.0
CW1 = CB1 / KAP**2 + (1 + CB2) / SIG


class Field:
    def __init__(self, x, eta, U, V, yb, nu, dist):
        self.x, self.eta, self.U, self.V, self.nu, self.d = x, eta, U, V, nu, np.maximum(dist, 1e-12)
        self.s = np.gradient(yb, x)[:, None] * np.ones_like(U)
        Ue, Ux_ = np.gradient(U, eta, axis=1), np.gradient(U, x, axis=0)
        Ve, Vx_ = np.gradient(V, eta, axis=1), np.gradient(V, x, axis=0)
        self.Uy, self.Vy = Ue, Ve
        self.Ux, self.Vx = Ux_ - self.s * Ue, Vx_ - self.s * Ve
        self.S2 = 2 * self.Ux**2 + 2 * self.Vy**2 + (self.Uy + self.Vx) ** 2
        self.Om = np.abs(self.Uy - self.Vx)
        self.W = V - self.s * U
        self.m = 1 + self.s**2
        nx, ny = U.shape; self.shape = (nx, ny)
        self.idx = np.arange(nx * ny).reshape(nx, ny)

    def assemble(self, G, Su, Sp, bc_bot, phi_in, dtau, phi_old, bot_val=None):
        """A phi = b for U.grad phi - m d_eta(G d_eta phi) = Su + Sp phi, with a pseudo-time term (phi-phi_old)/dtau.
        Vectorised; boundary rows as declared (inflow Dirichlet where U > 0, else zero gradient)."""
        nx, ny = self.shape; I = self.idx; x, e = self.x, self.eta
        R, C, Vv = [], [], []; b = np.zeros((nx, ny))
        def put(mask, ii, jj, v):
            R.append(I[mask]); C.append(I[ii, jj][mask] if np.ndim(ii) else I[ii, jj]); Vv.append(np.broadcast_to(v, I.shape)[mask])
        ii, jj = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij")
        inner = (ii > 0) & (ii < nx - 1) & (jj > 0) & (jj < ny - 1)
        dxm = np.r_[1.0, np.diff(x)][:, None] * np.ones((nx, ny)); dxp = np.r_[np.diff(x), 1.0][:, None] * np.ones((nx, ny))
        dem = np.r_[1.0, np.diff(e)][None, :] * np.ones((nx, ny)); dep = np.r_[np.diff(e), 1.0][None, :] * np.ones((nx, ny))
        u, w = self.U, self.W
        aw = np.where(u > 0, u / dxm, 0.0); ae = np.where(u > 0, 0.0, -u / dxp)
        as_ = np.where(w > 0, w / dem, 0.0); an = np.where(w > 0, 0.0, -w / dep)
        Gp = 0.5 * (G + np.roll(G, -1, axis=1)); Gm = 0.5 * (G + np.roll(G, 1, axis=1))
        h = 0.5 * (dem + dep)
        cn = self.m * Gp / (dep * h); cs = self.m * Gm / (dem * h)
        an = an + cn; as_ = as_ + cs
        diag = 1.0 / dtau - Sp + aw + ae + as_ + an
        im1, ip1 = np.clip(ii - 1, 0, nx - 1), np.clip(ii + 1, 0, nx - 1); jm1, jp1 = np.clip(jj - 1, 0, ny - 1), np.clip(jj + 1, 0, ny - 1)
        put(inner, ii, jj, diag); put(inner, im1, jj, -aw); put(inner, ip1, jj, -ae); put(inner, ii, jm1, -as_); put(inner, ii, jp1, -an)
        b[inner] = (Su + phi_old / dtau)[inner]
        one = np.ones((nx, ny))
        bot = jj == 0
        if bc_bot == "dirichlet":
            put(bot, ii, jj, one); b[bot] = np.asarray(bot_val)[ii[bot]]
        else:
            put(bot, ii, jj, one); put(bot, ii, jp1, -one)
        top = (jj == ny - 1)
        put(top, ii, jj, one); put(top, ii, jm1, -one)
        left = (ii == 0) & (jj > 0) & (jj < ny - 1)
        lin = left & (u > 0); lout = left & ~(u > 0)
        put(lin, ii, jj, one); b[lin] = np.asarray(phi_in)[jj[lin]]
        put(lout, ii, jj, one); put(lout, ip1, jj, -one)
        right = (ii == nx - 1) & (jj > 0) & (jj < ny - 1)
        put(right, ii, jj, one); put(right, im1, jj, -one)
        A = sps.csr_matrix((np.concatenate(Vv), (np.concatenate(R), np.concatenate(C))), shape=(nx * ny, nx * ny))
        return A, b.ravel()

    def dtau(self, cfl):
        dx = np.gradient(self.x)[:, None] * np.ones(self.shape); de = np.gradient(self.eta)[None, :] * np.ones(self.shape)
        rate = np.abs(self.U) / dx + np.abs(self.W) / de + 1e-12
        return cfl / rate


def eta_grad(F, phi):
    return np.gradient(phi, F.eta, axis=1)


def solve_komega(F, k_in, w_in, bc_bot, kbot=None, wbot=None, iters=4000, cfl=1000.0, tol=1e-6, verbose=False):
    nx, ny = F.shape
    k = np.maximum(np.tile(k_in, (nx, 1)), 1e-10); w = np.maximum(np.tile(w_in, (nx, 1)), 1e-6)
    dt = F.dtau(cfl)
    for it in range(iters):
        wt = np.maximum(w, CLIM * np.sqrt(F.S2 / BS)); nut = k / wt
        P = nut * F.S2
        Gk = F.nu + SGS * k / w
        A, b = F.assemble(Gk, P, -BS * w, bc_bot, k_in, dt, k, kbot)
        kn = np.maximum(spsolve(A, b).reshape(nx, ny), 1e-12)
        cd = F.m * eta_grad(F, kn) * eta_grad(F, w); cd = np.where(cd > 0, SGD / w * cd, 0.0)
        Gw = F.nu + SGW * kn / w
        Su = AL * (w / wt) * F.S2 + cd + B0 * w * w; Sp = -2 * B0 * w
        A, b = F.assemble(Gw, Su, Sp, bc_bot, w_in, dt, w, wbot)
        wn = np.maximum(spsolve(A, b).reshape(nx, ny), 1e-6)
        ch = max(np.max(np.abs(kn - k) / (np.abs(kn) + 1e-6 * kn.max())), np.max(np.abs(wn - w) / wn))
        k, w = kn, wn
        if verbose and it % 50 == 0: print(it, ch, flush=True)
        if ch < tol: break
    wt = np.maximum(w, CLIM * np.sqrt(F.S2 / BS))
    return dict(k=k, w=w, nut=k / wt, iters=it + 1, change=ch)


def solve_sa(F, n_in, bc_bot, nbot=None, iters=4000, cfl=1000.0, tol=1e-6, verbose=False):
    nx, ny = F.shape
    n = np.maximum(np.tile(n_in, (nx, 1)), 0.0); dt = F.dtau(cfl)
    for it in range(iters):
        chi = n / F.nu; fv1 = chi**3 / (chi**3 + CV1**3); fv2 = 1 - chi / (1 + chi * fv1)
        St = np.maximum(F.Om + n * fv2 / (KAP**2 * F.d**2), 0.3 * F.Om)
        r = np.minimum(n / np.maximum(St * KAP**2 * F.d**2, 1e-30), 10.0); g = r + CW2 * (r**6 - r)
        fw = g * ((1 + CW3**6) / (g**6 + CW3**6)) ** (1 / 6)
        G = (F.nu + n) / SIG
        Su = CB1 * St * n + CB2 / SIG * F.m * eta_grad(F, n) ** 2
        Sp = -CW1 * fw * n / F.d**2
        A, b = F.assemble(G, Su, Sp, bc_bot, n_in, dt, n, nbot)
        nn = np.maximum(spsolve(A, b).reshape(nx, ny), 0.0)
        ch = np.max(np.abs(nn - n) / (np.abs(nn) + 1e-3 * nn.max() + 1e-30))
        n = nn
        if verbose and it % 50 == 0: print(it, ch, flush=True)
        if ch < tol: break
    chi = n / F.nu
    return dict(nt=n, nut=n * chi**3 / (chi**3 + CV1**3), iters=it + 1, change=ch)
