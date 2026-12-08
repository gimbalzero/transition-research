"""Mean-flow DNS profiles of canonical wall-bounded flows in one format.

Every profile is a half-domain from the wall (y = 0) to the centre (y = delta), in wall
units (u_tau, nu/u_tau):

    geometry   "channel" | "pipe" | "couette"
    Re_tau     delta u_tau / nu (delta = channel half-height h, pipe radius R)
    yp, eta    y+ and y/delta
    U          U+ (relative to the wall)
    uv         <u'v'>+ (negative: momentum flux towards the wall)
    tau        total shear stress / tau_w implied by the mean momentum balance:
               1 - eta (channel, pipe), 1 (Couette)
    source     reference

Sources (all public, see data/*/README):
  channel  Hoyas & Jimenez (2006, 2008) Re_tau 180-2000; Lozano-Duran & Jimenez (2014) 4200
           (torroja.dmt.upm.es)
  pipe     Pirozzoli (2024) JFM 989 A5 / Pirozzoli & Wei (2025), Re_tau 500-12000
           (newton.dma.uniroma1.it/pipe)
  couette  Pirozzoli, Bernardini & Orlandi (2014) JFM 758, Re_tau 171-986
           (newton.dma.uniroma1.it/couette); Hoyas & Oberlack (2024) JFM 987 R9, Re_tau 1000, 2000
           (www.fdy.tu-darmstadt.de, files Cou*.avg.txt)
  bl       Schlatter & Orlu (2010) zero-pressure-gradient boundary layer, Re_theta 670-4060
           (www.mech.kth.se/~pschlatt/DATA); delta = delta_99, tau taken from the DNS,
           profile extends beyond delta (eta > 1). Loaded only with include_bl=True.
  open_channel  Pirozzoli (2023), wall at y = 0, free-slip surface at y = delta,
           Re_tau 180-6000 (newton.dma.uniroma1.it/open_channel); tau = 1 - eta
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data"


@dataclass
class Profile:
    geometry: str
    Re_tau: float
    yp: np.ndarray
    U: np.ndarray
    uv: np.ndarray
    source: str
    meta: dict = field(default_factory=dict)

    @property
    def eta(self):
        return self.yp / self.Re_tau

    @property
    def tau(self):
        if "tau" in self.meta:                       # non-parallel flows: from the DNS itself
            return self.meta["tau"]
        return np.ones_like(self.yp) if self.geometry == "couette" else 1.0 - self.eta

    @property
    def name(self):
        return f"{self.geometry}{self.Re_tau:.0f}"

    def bulk(self):
        """U_b+ (channel, Couette half: plain average; pipe: area average)."""
        return bulk_velocity(self.geometry, self.yp, self.U, self.Re_tau)


def bulk_velocity(geometry, yp, U, Re_tau):
    eta = yp / Re_tau
    if geometry == "pipe":
        return 2.0 * np.trapezoid(U * (1.0 - eta), eta)
    return np.trapezoid(U, eta)


def _numeric_rows(path, comment=("%", "#", "*")):
    rows = []
    for line in Path(path).read_text(errors="replace").splitlines():
        s = line.strip()
        if not s or s[0] in comment:
            continue
        try:
            rows.append([float(x) for x in s.split()])
        except ValueError:
            continue
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def _channel(path, source, re_from_grid=False):
    txt = Path(path).read_text(errors="replace")
    re_tau = float(re.search(r"Re_\{\\tau\}\s*=\s*([\d.]+)", txt).group(1))
    a = _numeric_rows(path)
    if re_from_grid:
        # the header value is nominal; the file's own grid (y+ / (y/h) at the centre row) is the
        # Re_tau of the run. Re180: 186.3, so with the header value eta runs to 1.035 and the DNS
        # bulk velocity is 3.5% too high (Result 37).
        re_tau = float(a[-1, 1] / a[-1, 0])
    # columns: y/h y+ U+ u' v' w' -Om_z om_x' om_y' om_z' uv' ...
    return Profile("channel", re_tau, a[:, 1], a[:, 2], a[:, 10], source)


def _pipe(path):
    txt = Path(path).read_text(errors="replace")
    re_tau = float(re.search(r"Friction Reynolds number\s*=\s*([\d.Ee+-]+)", txt).group(1))
    re_b = float(re.search(r"Bulk Reynolds number\s*=\s*([\d.Ee+-]+)", txt).group(1))
    lam = float(re.search(r"Friction (?:factor|coefficient)\s*=\s*([\d.Ee+-]+)", txt).group(1))   # Darcy lambda = 8/Ub+^2
    a = _numeric_rows(path)
    # columns: y+ Uz+ P+ uz2 ur2 ut2 uz_ur p2 ; u_z u_r with r towards the axis -> uv = -uz_ur
    yp, U, uzur = a[:, 0], a[:, 1], a[:, 6]
    uv = -np.abs(uzur)          # u_r is positive towards the axis in the source; flux is to the wall
    return Profile("pipe", re_tau, yp, U, uv, "Pirozzoli (2024) JFM 989 A5",
                   meta=dict(Re_b=re_b, friction_factor=lam))


def _couette(path):
    a = _numeric_rows(path)
    m = re.search(r"(?:coue|Cou)(\d+)", Path(path).name)
    # columns: y/h y+ U+ u' v' w' u'v'+
    yp = a[:, 1]
    re_tau = yp[-1] / a[-1, 0]
    src = ("Hoyas & Oberlack (2024) JFM 987 R9" if Path(path).name.startswith("Cou")
           else "Pirozzoli, Bernardini & Orlandi (2014) JFM 758")
    return Profile("couette", re_tau, yp, a[:, 2], a[:, 6], src, meta=dict(nominal=int(m.group(1))))


def _open_channel(path):
    a = _numeric_rows(path)
    line = [l for l in Path(str(path).replace("_profiles", "_flowprop")).read_text().splitlines()
            if l.strip() and not l.lstrip().startswith("#")][0]
    prop = [float(x) for x in line.split()[:3]]            # Re_b, Re_tau, 2/Ub+^2
    # columns: y+ U+ uu vv ww uv ; the source stores -<uv> (positive)
    yp = a[:, 0]
    return Profile("open_channel", float(prop[1]), yp, a[:, 1], -np.abs(a[:, 5]),
                   "Pirozzoli (2023) JFM 971 A15, open channel", meta=dict(Re_b=float(prop[0])))


def _bl(path):
    txt = Path(path).read_text(errors="replace")
    num = lambda key: float(re.search(key + r"\s*=\s*([\d.Ee+-]+)", txt).group(1))
    a = _numeric_rows(path)
    # columns: y/d99 y+ U+ urms vrms wrms uv+ prms pu pv S F dU+/dy+ V+ ...
    eta, yp, U, uv, S = a[:, 0], a[:, 1], a[:, 2], a[:, 6], a[:, 12]
    re_tau = yp[1] / eta[1]
    return Profile("bl", re_tau, yp, U, uv, "Schlatter & Orlu (2010) JFM 659",
                   meta=dict(tau=S - uv, Re_theta=num(r"Re_\{\\theta\}"), cf=num("c_f"), dUdy=S))


def load_all(include_bl=False, channel_re_from_grid=False):
    """channel_re_from_grid=True takes each channel's Re_tau from its own y+/(y/h) grid instead of the
    nominal header value (default False keeps the behaviour of the existing scripts; see Result 37)."""
    out = []
    for f in sorted((DATA / "channel_dns").glob("hoyas_jimenez_Re*.prof")):
        out.append(_channel(f, "Hoyas & Jimenez (2006, 2008)", channel_re_from_grid))
    f = DATA / "channel_dns" / "lozano_jimenez_Re4200.prof"
    if f.exists():
        out.append(_channel(f, "Lozano-Duran & Jimenez (2014)", channel_re_from_grid))
    for f in sorted((DATA / "pipe_dns").glob("Pipe_profiles_Retau*.dat")):
        out.append(_pipe(f))
    for f in sorted((DATA / "couette_dns").glob("coue*.dat")) + sorted((DATA / "couette_dns").glob("Cou*.avg.txt")):
        out.append(_couette(f))
    for f in sorted((DATA / "open_channel_dns").glob("oc_Retau*_profiles.dat")):
        out.append(_open_channel(f))
    if include_bl:
        for f in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
            out.append(_bl(f))
    return sorted(out, key=lambda p: (p.geometry, p.Re_tau))


def by_name(profiles=None):
    return {p.name: p for p in (profiles or load_all())}
