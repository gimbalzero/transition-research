"""Driver of the D81 K2c runs (reports/turbmom_derivations.md, D81 §10-§10.4; judged SOUND WITH LIMITS, rev11).

    tools/run_resumable.sh d81_k2c logs/d81_k2c.log 'validation/turbmom_d81_k2c.ckpt/*.npz' -- \
        .venv/bin/python tools/d81_k2c_run.py

Each job (§10.2 table) is time-accurate 2D-3C (nx = 1) on flow3d_rans with hz_imp on, seeded by k2c.seed_modes,
with the adaptive nu_imp of k2c.NuImpController (start 1.5 max nu_t of the base). Each job checkpoints every
CKPT_EVERY time units into validation/turbmom_d81_k2c.ckpt/<job>.npz (atomic) and, when finished, writes
data/d81_k2c/<job>.npz: per 50-time-unit block from t = 100 the sums of the time- and z-mean profile (Couette in the
walls' mean frame), of U_c+, of the mean wall shear and of the box rms of v, the step counts, the bad-job reasons and
the readings. validation/turbmom_d81_k2c.py applies the frozen decision to those files.

The decision number of a job, its SE and the extension (to t = 500 when SE is above its bound at t = 300) are also
computed here, with the same functions, because the extension rule needs them during the run.
"""
from __future__ import annotations

import json
import os
import sys
import time
import traceback
from multiprocessing import get_context
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
from turbmom import flow3d_rans as FR, k2c  # noqa: E402
import turbmom_d81_k2c_pre as PRE  # noqa: E402

PI = np.pi
CKDIR = ROOT / "validation" / "turbmom_d81_k2c.ckpt"
OUTDIR = ROOT / "data" / "d81_k2c"
DT0 = {"couette": 0.01, "channel": 0.005}
GRID = {"couette": {"R1": (128, 64), "R2": (192, 96)}, "channel": {"R1": (128, 96), "R2": (192, 144)}}
LZ = {"couette": 4 * PI, "channel": PI}
SEEDS = {"a": (1, 0.05), "b": (2, 0.5)}
MODEL = {"D81": "rdt2", "C1": "qcr", "C0": "boussinesq"}
SE_BOUND = {"couette": 0.3, "channel": 0.1}
T0, BLOCK, TEND, TEXT = 100.0, 50.0, 300.0, 500.0     # window start, block length, end, extended end
STEADY_FROM, STEADY_TOL = 50.0, 1e-9
CKPT_EVERY = 10.0
CKPT_WALL = float(os.environ.get("CKPT_WALL", "120"))   # also save at a whole time unit once this many wall seconds passed


def jobs():
    """(name, geo, model, grid, seed, dt factor), longest first."""
    out = []
    for geo in ("channel", "couette"):
        out += [(f"{geo}_D81_R2_a_h", geo, "D81", "R2", "a", 0.5),
                (f"{geo}_D81_R2_a", geo, "D81", "R2", "a", 1.0),
                (f"{geo}_D81_R2_b", geo, "D81", "R2", "b", 1.0),
                (f"{geo}_D81_R1_a", geo, "D81", "R1", "a", 1.0),
                (f"{geo}_C1_R1_a", geo, "C1", "R1", "a", 1.0),
                (f"{geo}_C0_R2_a", geo, "C0", "R2", "a", 1.0)]
    return out


# ------------------------------------------------------------------------------------------------- per job
class Job:
    def __init__(self, spec, T0=T0, BLOCK=BLOCK, TEND=TEND, TEXT=TEXT, ckpt_every=CKPT_EVERY, ckpt_wall=None, grid=None, every=1.0,
                 steady_from=STEADY_FROM, ckdir=CKDIR, outdir=OUTDIR, hi=1.1):
        self.ckdir, self.outdir, self.hi = Path(ckdir), Path(outdir), hi
        self.name, self.geo, self.model, self.grid, self.seed, self.dtf = spec
        self.T0, self.BLOCK, self.TEND, self.TEXT = T0, BLOCK, TEND, TEXT
        self.ckpt_every, self.every, self.steady_from = ckpt_every, every, steady_from
        self.ckpt_wall = CKPT_WALL if ckpt_wall is None else ckpt_wall   # when to save only; results do not depend on it
        N, nz = grid if grid is not None else GRID[self.geo][self.grid]
        self.N, self.nz = N, nz
        self.dt = DT0[self.geo] * self.dtf

    def build(self):
        geo = self.geo
        S0, s0, _, _ = PRE.base(geo, self.N)
        self.U0, self.k0, self.om0 = s0.U.copy(), s0.k[:, 0, 0].copy(), s0.om[:, 0, 0].copy()
        self.e1d = PRE.composite_error(geo, S0.y, s0.U)
        kw = dict(flow="couette", Px=0.0, drive="shear", tau_w=1.0) if geo == "couette" else \
            dict(flow="channel", Px=1.0)
        p = FR.RansParams(nx=1, ny=self.N + 1, nz=self.nz, Lz=LZ[geo], Re=PRE.ROWS[geo][1], dt=self.dt,
                          model=MODEL[self.model], c_qcr=0.3 if self.model == "C1" else None,
                          nu_imp=1.5 * float(np.max(self.k0 / self.om0)), hz_imp=True, **kw)
        self.S = FR.Solver(p)
        self.nu_imp0 = p.nu_imp
        self.wq = self.S.wq
        self.nunit = int(round(self.every / self.dt))
        self.nck = int(round(self.ckpt_every / self.dt))

    def fresh(self):
        S = self.S
        rng, A = SEEDS[self.seed]
        vh, eh = k2c.seed_modes(S, rng, A)
        s = S.state_from_modes(vh, eh, U=self.U0, k=self.k0, om=self.om0)
        nb = int(round((self.TEXT - self.T0) / self.BLOCK))
        ny = self.N + 1
        a = dict(Usum=np.zeros((nb, ny)), Ucsum=np.zeros(nb), tausum=np.zeros(nb), avsum=np.zeros(nb),
                 cnt=np.zeros(nb, dtype=np.int64), Espec=np.zeros(self.S.Mz + 1), Espec_n=np.zeros(1, np.int64),
                 series=np.zeros((0, 6)), snap=None, clipW=None, steady=np.zeros(1, np.int64),
                 Tend=np.array([self.TEND]), E0=np.array([S.perturbation_energy(s)]), bad=np.array(""),
                 lastclip=np.zeros(2, np.int64))
        C = k2c.NuImpController(every=self.every, hi=self.hi)
        return s, a, C

    # --- quantities
    def frame_U(self, s):
        U = s.U
        if self.geo == "couette":
            c = 0.5 * (U[0] + U[-1])
            return U - c, 0.5 * (U[0] - U[-1]), c
        return U, 0.0, 0.0

    def tau(self, s):
        w = self.S.wall_shear(s)
        return 0.5 * (w["tau_lower"] - w["tau_upper"]) if self.geo == "channel" else \
            0.5 * (w["tau_lower"] + w["tau_upper"])

    def v_rms(self, s):
        v = self.S.to_physical(s.v)
        return float(np.sqrt(0.5 * self.wq @ np.mean(v**2, axis=(1, 2))))

    def x_of(self, U, Uc=None):
        e = PRE.composite_error(self.geo, self.S.y, U)
        return e if self.geo == "couette" else e - self.e1d

    def batches(self, a, Tend):
        """Decision numbers of the 4 batches over W = [T0, Tend] and of the whole window."""
        nb = int(round((Tend - self.T0) / self.BLOCK))
        per = nb // 4
        xs = []
        for i in range(4):
            sl = slice(i * per, (i + 1) * per)
            n = a["cnt"][sl].sum()
            xs.append(self.x_of(a["Usum"][sl].sum(0) / n))
        n = a["cnt"][:nb].sum()
        x = self.x_of(a["Usum"][:nb].sum(0) / n)
        se = float(np.std(xs, ddof=1) / 2.0)
        return x, se, xs

    def snapshot(self, s):
        """U, then u, v, w (spectral, real and imaginary parts), k, om: stacked with their sizes for rel_change."""
        uh, vh, wh = self.S.velocity_hat(s)
        parts = [s.U] + [np.concatenate([q.real.ravel(), q.imag.ravel()]) for q in (uh, vh, wh)] + \
            [s.k.ravel(), s.om.ravel()]
        self._sizes = [p_.size for p_ in parts]
        return np.concatenate(parts)

    def rel_change(self, a_, b_):
        """max over the fields U, u, v, w, k, om of max |change| / max |field|."""
        out, i = 0.0, 0
        for n_ in self._sizes:
            x, y = a_[i:i + n_], b_[i:i + n_]
            m = float(np.max(np.abs(x)))
            if m > 0:
                out = max(out, float(np.max(np.abs(x - y))) / m)
            i += n_
        return out

    # --- checkpoint
    def save(self, s, a, C):
        self.ckdir.mkdir(parents=True, exist_ok=True)
        path = self.ckpath()
        tmp = str(path) + ".tmp"
        d = {f"s_{k}": v for k, v in s.arrays().items()}
        d.update(t=np.array(s.t), step=np.array(s.step), meta=np.array(repr(sorted(s.meta.items()))),
                 nu_imp=np.array(self.S.p.nu_imp), C=np.array(json.dumps(C.state())),
                 nclip=np.array([self.S.nclip_k, self.S.nclip_om]))
        for k_, v in a.items():
            if v is None:
                continue
            d["a_" + k_] = v
        with open(tmp, "wb") as f:
            np.savez(f, **d)
            f.flush(); os.fsync(f.fileno())
        os.replace(tmp, path)

    def ckpath(self):
        return self.ckdir / f"{self.name}.npz"

    def load(self):
        import ast
        with np.load(self.ckpath(), allow_pickle=False) as d:
            st = {k[2:]: d[k].copy() for k in d.files if k.startswith("s_")}
            s = FR.RState(st["v"], st["phi"], st["eta"], st["U"], st["W"], float(d["t"]), int(d["step"]),
                          dict(ast.literal_eval(str(d["meta"]))), st.get("k"), st.get("om"))
            a = {k[2:]: d[k].copy() for k in d.files if k.startswith("a_")}
            a.setdefault("snap", None); a.setdefault("clipW", None)
            if a["bad"].shape == ():
                a["bad"] = np.array(str(a["bad"]))
            nu = float(d["nu_imp"]); cs = json.loads(str(d["C"])); ncl = d["nclip"].copy()
        if nu != self.S.p.nu_imp:
            self.S.set_nu_imp(nu)
        self.S.nclip_k, self.S.nclip_om = int(ncl[0]), int(ncl[1])
        C = k2c.NuImpController(every=self.every, hi=self.hi); C.load(cs)
        return s, a, C

    # --- the march
    def run(self, resume=False, abort_at=None, log=print):
        self.build()
        S = self.S
        if resume and self.ckpath().exists():
            s, a, C = self.load()
            log(f"{self.name}: resumed from t {s.t:.3f} (step {s.step})")
        else:
            s, a, C = self.fresh()
        dt = self.dt
        t_start = time.time()
        t_saved = t_start
        while True:
            Tend = float(a["Tend"][0])
            if s.t >= Tend - 0.5 * dt or a["steady"][0] or str(a["bad"]):
                if str(a["bad"]) or a["steady"][0] or Tend >= self.TEXT - 0.5 * dt:
                    break
                x, se, _ = self.batches(a, Tend)
                if se > SE_BOUND[self.geo]:
                    a["Tend"] = np.array([self.TEXT])
                    log(f"{self.name}: SE {se:.3f} above {SE_BOUND[self.geo]} at t {Tend:.0f}: extended to {self.TEXT:.0f}")
                    continue
                break
            if a["clipW"] is None and s.t >= self.T0 - 0.5 * dt:
                a["clipW"] = np.array([S.nclip_k, S.nclip_om])      # every step after this one is inside W
            c0 = (S.nclip_k, S.nclip_om)
            S.step(s)
            a["lastclip"] = np.array([S.nclip_k - c0[0], S.nclip_om - c0[1]])
            n = s.step
            t = s.t
            if t > self.T0 + 0.5 * dt:
                b = int((t - self.T0 - 0.5 * dt) // self.BLOCK)
                Uf, Uc, _ = self.frame_U(s)
                a["Usum"][b] += Uf; a["Ucsum"][b] += Uc; a["tausum"][b] += self.tau(s)
                a["avsum"][b] += self.v_rms(s); a["cnt"][b] += 1
            if n % self.nunit == 0:
                fields = (s.U, s.v, s.eta, s.k, s.om)
                if not all(np.all(np.isfinite(f)) for f in fields):
                    a["bad"] = np.array("non-finite value"); continue
                r = C.check(S, s)
                if r == "void":
                    a["bad"] = np.array(f"nu_t/nu_imp {C.max_ratio:.3f} > 1.2 at t {t:.2f}"); continue
                Uf, Uc, c = self.frame_U(s)
                ub = Uc if self.geo == "couette" else S.bulk_velocity(s)
                av = self.v_rms(s)
                a["series"] = np.vstack([a["series"], [t, ub, c, av, S.p.nu_imp, S.perturbation_energy(s)]])
                if t > self.T0 + 0.5 * dt:                       # z-spectrum of v (reading)
                    vh = s.v[:, :, 0]
                    E = np.array([float(self.wq @ (np.abs(vh[:, m]) ** 2)) for m in range(S.Mz + 1)])
                    a["Espec"] += E; a["Espec_n"] += 1
                snap = self.snapshot(s)
                if a["snap"] is not None and t >= self.steady_from - 0.5 * dt:
                    ch = self.rel_change(snap, a["snap"])
                    if ch < STEADY_TOL:
                        a["steady"] = np.array([1])
                a["snap"] = snap
                if self.model == "C0" and S.perturbation_energy(s) < 1e-12 * float(a["E0"][0]):
                    a["steady"] = np.array([1])                 # control: decayed to the base
            if n % self.nck == 0 or (n % self.nunit == 0 and time.time() - t_saved >= self.ckpt_wall):
                self.save(s, a, C)
                t_saved = time.time()
                if abort_at is not None and n >= abort_at:
                    raise KeyboardInterrupt(f"abort at step {n}")
        return self.finish(s, a, C, time.time() - t_start)

    def finish(self, s, a, C, wall):
        S = self.S
        bad = str(a["bad"])
        steady = bool(a["steady"][0])
        Tend = float(a["Tend"][0])
        if not bad and not steady and a["clipW"] is not None and \
                (S.nclip_k, S.nclip_om) != tuple(int(q) for q in a["clipW"]):
            bad = f"positivity clip inside W (k {S.nclip_k - int(a['clipW'][0])}, om {S.nclip_om - int(a['clipW'][1])})"
        if not bad and steady and int(np.sum(a["lastclip"])) > 0:
            bad = f"positivity clip at the final step of a STEADY job ({a['lastclip'].tolist()})"
        res = dict(name=self.name, geo=self.geo, model=self.model, grid=self.grid, seed=self.seed, dt=self.dt,
                   N=self.N, nz=self.nz, e1d=self.e1d, t=s.t, steps=s.step, steady=steady, Tend=Tend, bad=bad,
                   nu_imp0=self.nu_imp0, nu_imp=S.p.nu_imp, resets=C.resets, max_ratio=C.max_ratio,
                   clips=(S.nclip_k, S.nclip_om), wall_s=wall)
        Uf, Uc, c = self.frame_U(s)
        res["x_final"] = self.x_of(Uf) if np.all(np.isfinite(Uf)) else float("nan")
        res["av_final"] = self.v_rms(s) if np.all(np.isfinite(s.v)) else float("nan")
        if not bad:
            if steady:
                res.update(x=res["x_final"], se=0.0, av=res["av_final"], tau=self.tau(s))
            else:
                x, se, xs = self.batches(a, Tend)
                nb = int(round((Tend - self.T0) / self.BLOCK)); n = a["cnt"][:nb].sum()
                res.update(x=x, se=se, xb=xs, av=float(a["avsum"][:nb].sum() / n),
                           tau=float(a["tausum"][:nb].sum() / n), Uc=float(a["Ucsum"][:nb].sum() / n))
                if se > SE_BOUND[self.geo]:
                    res["bad"] = f"SE {se:.3f} above {SE_BOUND[self.geo]} after the extension"
            if self.geo == "channel" and abs(res["tau"] - 1.0) > 1e-3:
                res["bad"] = f"channel mean wall shear {res['tau']:.5f} off 1 by more than 0.1%"
        # roll share of -<uv> at the centre (Couette; reading): -<u'v'>_z at y = 0 over the total stress 1
        try:
            if self.geo == "couette" and np.all(np.isfinite(s.v)):
                uh, vh, _ = S.velocity_hat(s)
                u, v = S.to_physical(uh), S.to_physical(vh)
                j = self.N // 2
                res["roll_share_centre"] = float(-np.mean((u[j] - u[j].mean()) * v[j]))
        except Exception as e:
            res["roll_share_centre"] = f"n/a ({e})"
        # realizability of the final state (reading)
        try:
            _, vel, A = S.gradients(s)
            R = S.kw_terms(s, vel, A)["R"]
            k = np.maximum(s.k, 1e-300)[..., None]
            ev = np.linalg.eigvalsh(R / (2 * k[..., None]))
            m = s.k > 1e-8 * np.max(s.k)
            res["min_eig_R2k"] = float(np.min(ev[m]))
        except Exception as e:                                        # a reading only
            res["min_eig_R2k"] = f"n/a ({e})"
        self.outdir.mkdir(parents=True, exist_ok=True)
        out = {k_: a[k_] for k_ in ("Usum", "Ucsum", "tausum", "avsum", "cnt", "Espec", "Espec_n", "series")}
        out.update(y=S.y, U_final=Uf, U_base=self.U0, result=np.array(json.dumps(res, default=float)))
        tmp = self.outdir / f"{self.name}.npz.tmp"
        with open(tmp, "wb") as f:
            np.savez(f, **out)
        os.replace(tmp, self.outdir / f"{self.name}.npz")
        self.final_state = s
        return res


def run_job(spec):
    name = spec[0]
    if (OUTDIR / f"{name}.npz").exists():
        with np.load(OUTDIR / f"{name}.npz") as d:
            return json.loads(str(d["result"]))
    J = Job(spec)
    try:
        r = J.run(resume=os.environ.get("RESUME") == "1")
    except MemoryError as e:
        r = dict(name=name, bad=f"MemoryError: {e}")
    except Exception as e:                                           # any exception makes the job bad (§10.3)
        r = dict(name=name, bad=f"{type(e).__name__}: {e}", trace=traceback.format_exc()[-800:])
        OUTDIR.mkdir(parents=True, exist_ok=True)
        np.savez(OUTDIR / f"{name}.npz", result=np.array(json.dumps(r, default=float)))
    print(f"{name}: finished: {json.dumps({k: r.get(k) for k in ('x', 'se', 'av', 'steady', 'bad', 'steps', 'wall_s')}, default=float)}",
          flush=True)
    return r


def main():
    np.seterr(over="ignore", invalid="ignore")
    js = jobs()
    with get_context("fork").Pool(int(os.environ.get("NWORK", "4")), maxtasksperchild=1) as pool:
        for _ in pool.imap_unordered(run_job, js, chunksize=1):
            pass
    print("all jobs finished", flush=True)


if __name__ == "__main__":
    main()
