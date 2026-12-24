"""The readings of reports/turbmom_ops/b1d/v2_hst_plan.md (sections 4, 7, 8), from the sealed samples of tools/hst_dns_run.py.

    python tools/hst_stationary_readings.py states   CONFIG.json     every state's checks; no mean is printed. (The grid test and the box test
                                                                     run inside reading1; a miss of the grid test shows there as "open")
    python tools/hst_stationary_readings.py reading1 CONFIG.json     b_33 and |b|; writes CONFIG.json.reading1.txt
    python tools/hst_stationary_readings.py reading2 CONFIG.json     the split; refuses unless reading1's file is committed, on the
                                                                     remote branch, and equal to reading 1 computed again

CONFIG: {"A1": {"R": 0, "grid": [..], "box": [..], "re_z": 1000, "discard": 100, "files": ["a.sealed.csv", ..]}, "A2": .., "E": .., "A1c": .., "Ec": ..}
Several files are pieces of one run with different seeds; the discard is taken from each.  All ratios are ratios of means.  S = 1.
The series of a ratio is its linearised deviation (sum over the raw terms of derivative x deviation from the mean): its mean's error is the ratio's error."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.stats import f as fdist

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validation"))
import turbmom_v2_hst_rehearsal as rules  # noqa: E402  (the rehearsed rules and limits themselves)

IJ = ("11", "22", "33", "12")
RAW = [f"{n}_{c}" for n in ("R", "Pi_rapid", "Pi_slow", "eps", "R_line", "eps_line") for c in IJ]
FACTOR, SHORTEST, LEAST = 2., 40., 8                      # line 13
TRIGGER = .05                                             # rule 1: above this difference of the mode's shares reading 1 is open
DELTA = np.array([1., 1., 1., 0.])


def numbers(z, no_mode=False):
    """raw means -> b11 b22 b12, rapid d 33 12, L d 33 12 (over S k), eps/(S k); d = 11 - 22.  no_mode: section 4, rule 1's recipe"""
    R, rapid, slow, eps, R_line, eps_line = np.asarray(z).reshape(6, 4)
    if no_mode:
        R, eps = R - R_line, eps - eps_line
    k, e = R[:3].sum() / 2, eps[:3].sum() / 2
    b, L = R / (2 * k) - DELTA / 3, (slow - eps + 2 / 3 * e * DELTA) / k
    three = lambda t: [t[0] - t[1], t[2], t[3]]
    return np.array([b[0], b[1], b[3], *three(rapid / k), *three(L), e / k])


def derivative(z, no_mode=False):
    h = 1e-6 * max(abs(np.asarray(z)).max(), 1e-12)
    return np.array([(numbers(z + d, no_mode) - numbers(z - d, no_mode)) / (2 * h) for d in h * np.eye(len(z))]).T


def independence(pieces, step):
    """shear times per independent sample, per column: 1 + 2 sum of the autocorrelation to its first zero, pooled over the pieces; zero-mean columns"""
    n = min(len(p) for p in pieces) // 2
    c = 0
    for p in pieces:
        F = np.fft.rfft(p, 2 * len(p), axis=0)
        c = c + np.fft.irfft(abs(F)**2, axis=0)[:n]
    c = c / c[:1]
    return step * (1 + 2 * np.where(np.cumsum(c <= 0, axis=0) == 0, c, 0)[1:].sum(0))


class State:
    def __init__(self, pieces):
        """pieces: list of (t, raw samples) after the discard"""
        self.z = np.concatenate([x for _, x in pieces]).mean(0)
        self.q, self.q0 = numbers(self.z), numbers(self.z, True)
        k = [x[:, :3].sum(1) / 2 for _, x in pieces]
        lnk = np.log(np.concatenate(k)).mean()
        D, D0 = derivative(self.z), derivative(self.z, True)
        dev = [np.hstack([(x - self.z) @ D.T, (np.log(ki) - lnk)[:, None], (x - self.z) @ D0.T]) for (_, x), ki in zip(pieces, k)]
        step = np.mean([(t[-1] - t[0]) / (len(t) - 1) for t, _ in pieces])
        seven = [0, 1, 2, 3, 4, 5, 10]
        self.time = float(independence([d[:, seven] for d in dev], step).max())
        self.block = max(SHORTEST, np.ceil(FACTOR * self.time))
        first, second = [], []
        for (t, _), d in zip(pieces, dev):
            i = ((t - t[0]) / self.block + 1e-9).astype(int)
            n = int((t[-1] - t[0] + step) / self.block + 1e-9)
            m = [d[i == j].mean(0) for j in range(n)]
            first, second = first + m[:n // 2], second + m[n // 2:]
        self.blocks, self.p_drift = len(first) + len(second), None
        self.decided = min(len(first), len(second)) >= LEAST
        if self.decided:
            a, b = np.array(first), np.array(second)
            self.p_drift = hotelling(a[:, seven], b[:, seven])
            C = np.cov(np.vstack([a, b]).T) / self.blocks
            self.C, self.C0 = C[:10, :10], C[11:, 11:]
        s = self.z.reshape(6, 4)
        self.share, self.share_uv = s[4, :3].sum() / s[0, :3].sum(), s[4, 3] / s[0, 3]
        self.steady = self.decided and self.p_drift > rules.KEEP


def hotelling(a, b):
    n1, n2, p = len(a), len(b), a.shape[1]
    S = ((n1 - 1) * np.cov(a.T) + (n2 - 1) * np.cov(b.T)) / (n1 + n2 - 2)
    d = a.mean(0) - b.mean(0)
    t2 = n1 * n2 / (n1 + n2) * d @ np.linalg.solve(S, d)
    return float(fdist.sf(t2 * (n1 + n2 - p - 1) / (p * (n1 + n2 - 2)), p, n1 + n2 - p - 1))


BOX_L = np.array([0, 0, 0, .005, .005, .005, 0])           # on L at given stresses, as on the rapid part


def loss_lines(z):
    """L = -g1 (eps/(S k)) b for two states of (b11 b22 b12 Ld L33 L12 x)"""
    d = lambda v: -v[6] * np.array([v[0] - v[1], -v[0] - v[1], v[2]])
    return np.append(z[3:6], z[10:13]), np.append(d(z[:7]), d(z[7:]))[:, None]


def pair(qa, Ca, qe, Ce, ka, ke, nu):
    """reading 1, rapid, L for one R = 0 run and E"""
    one, rapid, _ = rules.read_pair(qa[:6], qe[:6], Ca[:6, :6], Ce[:6, :6], ka, ke, nu)
    s, Z = [0, 1, 2, 6, 7, 8, 9], np.zeros((7, 7))
    cov = np.block([[Ca[np.ix_(s, s)] + np.diag((ka * BOX_L)**2), Z], [Z, Ce[np.ix_(s, s)] + np.diag((ke * BOX_L)**2)]])
    return [one, rapid, rules.label(*rules.test(np.append(qa[s], qe[s]), cov, loss_lines, nu)[:3], rules.SHARP2, rules.MATTERS2)]


def three_runs(q, C, nu):
    """rules 2 and 3 and the agreement of A1 with E and A2 with E"""
    k = rules.box_factor(np.array([v[:6] for v in q]), [c[:6, :6] for c in C], nu)
    out = []
    for i in (0, 1):
        a, twice = (pair(q[i], C[i], q[2], C[2], k, m * k, nu) for m in (1, 2))
        out.append(["open" if u == "varies" and v != "varies" else u for u, v in zip(a, twice)])
    return [u if u == v else "open" for u, v in zip(*out)], k


def readings(st):
    """st: dict of the five states, all met. Returns answers for reading 1, rapid part, L, and notes"""
    nu = min(s.blocks for s in st.values()) - 1
    for a, c in (("A1", "A1c"), ("E", "Ec")):
        if not rules.grids_agree(st[a].q[:6], st[a].C[:6, :6], st[c].q[:6], st[c].C[:6, :6], nu):
            return ["open"] * 3, [f"{a} and {c} differ: every reading open, numbers not converged"]
    runs = [st[n] for n in ("A1", "A2", "E")]
    r, k = three_runs([s.q for s in runs], [s.C for s in runs], nu)
    notes = [f"box error times {k:.2f}"]
    sa, sa2, se = (s.share for s in runs)
    r0, k0 = three_runs([s.q0 for s in runs], [s.C0 for s in runs], nu)       # T1: always repeated without the mode
    r = [r[0]] + [u if u == v else "open" for u, v in zip(r[1:], r0[1:])]
    notes.append(f"rapid part and L repeated without the mode (box error times {k0:.2f})")
    if max(sa, sa2, se) > .10 or max(abs(sa - se), abs(sa2 - se)) > TRIGGER:  # T2: reading 1 has no recipe
        r[0] = "open"
        notes.append("mode's share: reading 1 open")
    return r, notes


def outcome(r):
    _, rapid, L = r
    if "varies" in (rapid, L):
        return "both vary" if rapid == L else "rapid part varies" if rapid == "varies" else "L varies"
    return "neither: both read constant" if rapid == L == "constant" else "no conclusion"


def load(entry):
    pieces, loss = [], []
    for name in entry["files"]:
        with open(name, newline="") as f:
            rows = list(csv.DictReader(f))
        t = np.array([float(r["t"]) for r in rows])
        use = t >= entry["discard"]
        x = np.array([[float(r[c]) for c in RAW] for r in rows])[use]
        d = np.array([[float(r[f"dropped_{c}"]) for c in IJ] for r in rows])[use]
        pieces.append((t[use], x))
        loss.append((d[-1] - d[0]) / (t[use][-1] - t[use][0]) / (x[:, :3].sum(1).mean() / 2))
    return pieces, float(abs(np.array(loss)).max())


def checks(name, e, s, loss):
    """section 4's conditions; prints no mean"""
    kmax = min(2 * np.pi * ((m - 1) // 3) / l for m, l in zip(e["grid"], e["box"]))
    nu = e["box"][2]**2 / e["re_z"]
    eta = (nu**3 / (s.z.reshape(6, 4)[3, :3].sum() / 2))**.25
    ok = {"steady": s.steady, "k_max eta": name.endswith("c") or kmax * eta >= 1.5, "loss": loss <= .002, "mode": s.share <= .20 and s.share_uv <= .20}
    print(f"{name:4s} time {s.time:.0f}, block {s.block:.0f}, blocks {s.blocks}, drift p {'not decided' if s.p_drift is None else f'{s.p_drift:.3g}'}; k_max eta {kmax*eta:.2f}; "
          f"loss {loss:.1e}; mode's share of k {s.share:.3f}, of -uv {s.share_uv:.3f}: " + ("met" if all(ok.values()) else "NOT MET (" + ", ".join(k for k, v in ok.items() if not v) + ")"))
    return all(ok.values())


def fingerprint(config, cfg):
    """hashes of the configuration, this script, the rules it imports and every sample file"""
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    names = [Path(config), Path(__file__), Path(rules.__file__)] + [Path(f) for n in ("A1", "A2", "E", "A1c", "Ec") for f in cfg[n]["files"]]
    return "".join(f"sha256 {sha(p)}  {p.name}\n" for p in names)


def first_reading(st, r, nu, marks):
    return f"reading 1: {r[0]}\n" + "".join(f"{n}: b_33 {-s.q[0]-s.q[1]:+.4f}, |b| {rules.size(s.q[:3]):.4f}\n" for n, s in st.items()) + f"blocks - 1: {nu}\n" + marks


def published(path):
    """the bytes of the file on the remote-tracking branch, after a fetch; None if it isn't there"""
    git = lambda *a: subprocess.run(["git", *a], cwd=path.resolve().parent, capture_output=True)
    up = git("rev-parse", "--abbrev-ref", "@{upstream}")
    if up.returncode:
        return None
    name = up.stdout.decode().strip()
    if git("fetch", "-q", *name.split("/", 1)).returncode:
        return None
    got = git("show", f"{name}:./{path.name}")
    return None if got.returncode else got.stdout


def main(what, config):
    cfg = json.loads(Path(config).read_text())
    first = Path(f"{config}.reading1.txt")
    remote = None
    if what == "reading2":
        remote = published(first)
        if remote is None or not first.exists() or first.read_bytes() != remote:
            sys.exit("reading 1 isn't on the remote branch as it is here: the split stays closed")
    st, met = {}, True
    for name in ("A1", "A2", "E", "A1c", "Ec"):
        pieces, loss = load(cfg[name])
        st[name] = State(pieces)
        met &= checks(name, cfg[name], st[name], loss)
    if not met:
        return print("a state isn't met: nothing is read")
    if what == "states":
        return print("all states met")
    nu = min(s.blocks for s in st.values()) - 1
    r, notes = readings(st)
    text = first_reading(st, r, nu, fingerprint(config, cfg))
    if what == "reading1":
        if first.exists() and first.read_text() != text:
            sys.exit(f"{first.name} exists and differs: not overwritten")
        first.write_text(text)
        return print(text, end="")
    if text.encode() != remote:
        sys.exit("reading 1 computed again differs from the committed file: the split stays closed")
    print(f"rapid part: {r[1]}\nL: {r[2]}\noutcome (section 7): {outcome(r)}\n" + "\n".join(notes))
    for n, s in st.items():
        print(f"{n}: b11 b22 b12, rapid 11-22 33 12, L 11-22 33 12, eps/(S k): " + " ".join(f"{v:+.4f}" for v in s.q))
        print(f"{'':{len(n)}}  errors: " + " ".join(f"{v:.4f}" for v in np.sqrt(np.diag(s.C))) + "; without the mode: " + " ".join(f"{v:+.4f}" for v in s.q0))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("states", "reading1", "reading2"):
        sys.exit(__doc__)
    main(*sys.argv[1:])
