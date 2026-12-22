"""The inventor's kill line on the published model's turning in a rotating pipe (D-PIPE, candidate C1), applied to
simulated <u_theta u_z> / <u_r u_z> (data/rotating_pipe_ashton2019).

Run:  python validation/turbmom_b1d_rsm_pipe_turning.py
Data only: no flow is solved. The model's algebraic value is computed exactly as in the inventor's scripts
(reports/turbmom_ops/ideas/inventor/2026-12-22_stabilised_scripts: dpipe.py, run.py, post.py), which are executed
here, on the Rome case at the same or the nearest bulk Reynolds number.
"""
import contextlib
import io
import os

import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
INV = os.path.join(ROOT, "reports", "turbmom_ops", "ideas", "inventor", "2026-12-22_stabilised_scripts")


def inventor():
    """The namespace of post.py up to its own main loop."""
    ns = {}
    here = os.getcwd()
    os.chdir(INV)
    try:
        run = open("run.py").read().split("for Re in (500,1140,2000):")[0]
        post = open("post.py").read().split("\n", 1)[1].split("for Re in (500,1140,2000):")[0]
        # their scripts name the author's scratch and checkout paths: load dpipe.py from here, with this checkout's data
        dpipe = open("dpipe.py").read().replace("/home/user/transition-research/", ROOT + "/")
        run = run.split("\n", 1)[1]
        with contextlib.redirect_stdout(io.StringIO()):
            exec(dpipe, ns)
            exec(run, ns)
            exec(post, ns)
    finally:
        os.chdir(here)
    return ns


def main():
    ns = inventor()
    d = np.genfromtxt(os.path.join(ROOT, "data", "rotating_pipe_ashton2019", "shear.csv"), delimiter=",", names=True,
                      dtype=None, encoding="ascii")

    def sim(reb, q, N, r):
        sel = (d["Re_b"] == reb) & (d["quantity"] == q) & np.isclose(d["N"], N)
        return np.interp(r, d["r_R"][sel], d["value_over_Ub2"][sel])

    def check_value():
        c = ns["get"](1140, "1")
        i = np.where((c["y"] >= 0.3) & (c["y"] <= 0.7))[0]
        x = [ns["pair"](c, j, 1) for j in i]
        return float(np.median([v[1] / v[0] for v in x]))

    print("model's algebraic tz/rz at Re_tau 1140, N 1 (the report quotes -2.9): %.2f" % check_value())
    print("medians over r/R 0.3 to 0.7; line: |simulated tz/rz| >= 0.7 of the model's kills the lead, below 0.5 supports")
    print("  %-22s %-4s %10s %10s %8s %s" % ("Re_b (model on Rome)", "N", "model", "simulated", "ratio", "simulated at r/R 0.3 0.5 0.7"))
    for reb, re_tau0, reb_rome in ((5300, 180, 5300), (19000, 500, 17000)):
        for N in ("0.5", "1", "3"):
            r3 = [0.3, 0.5, 0.7]
            rr = np.linspace(0.3, 0.7, 81)
            tz_rz = sim(reb, "uw", float(N), rr) / sim(reb, "uv", float(N), rr)
            s = float(np.median(tz_rz))
            at3 = sim(reb, "uw", float(N), r3) / sim(reb, "uv", float(N), r3)
            model, ratio = "-", "-"
            if N != "3":
                c = ns["get"](re_tau0, N)
                i = np.where((c["y"] >= 0.3) & (c["y"] <= 0.7))[0]
                x = [ns["pair"](c, j, 1) for j in i]
                m = float(np.median([v[1] / v[0] for v in x]))
                q = float(np.median(np.abs(tz_rz))) / abs(m)
                model, ratio = "%+.2f" % m, "%.2f" % q
            print("  %-22s %-4s %10s %+10.2f %8s %s" % ("%d (%d)" % (reb, reb_rome), N, model, s, ratio,
                                                        " ".join("%+.2f" % v for v in at3)))
    print("(N 3 is outside the line's range of N and is shown only.)")
    print("\nafter the fact: tz/rz when the candidate's factor chi multiplies the pair's turning terms (chi = 1 is the "
          "published model; the inventor needs chi 0.34-0.39 at N 1 and 0.45-0.46 at N 0.5 to match rz)")
    for re_tau0, N in ((180, "0.5"), (180, "1"), (500, "0.5"), (500, "1")):
        c = ns["get"](re_tau0, N)
        i = np.where((c["y"] >= 0.3) & (c["y"] <= 0.7))[0]
        out = []
        for chi in (1.0, 0.5, 0.35):
            x = [ns["pair"](c, j, chi) for j in i]
            out.append("chi %.2f: %+.2f" % (chi, np.median([v[1] / v[0] for v in x])))
        print("  Re_tau0 %4d N %-3s  %s" % (re_tau0, N, " | ".join(out)))


if __name__ == "__main__":
    main()
