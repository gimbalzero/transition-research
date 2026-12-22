"""EB-RSM against Manceau (2015) figure 8, spanwise-rotating channel. Run:  python validation/turbmom_b1d_rsm_published.py
Expected values and pass line: reports/turbmom_ops/b1d/rsm_published_rotating.md (committed before these solves).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

READ = {(2500, 1 / 6): (1.172, 0.690), (2500, 0.5): (1.212, 0.724), (2500, 1.5): (0.850, 0.653),
        (7000, 1 / 6): (1.097, 0.595), (7000, 0.5): (1.078, 0.573), (7000, 1.5): (0.603, 0.457)}
UTAU0 = {2500: 162.0 / 2500, 7000: 386.0 / 7000}            # starting fields only (table 2 of the paper)

if __name__ == "__main__":
    base, table = {}, []
    for reb, ro in [(r, 0.0) for r in UTAU0] + list(READ):
        p = dict(name="Re_b %d Ro %.4f" % (reb, ro), Re_b=float(reb), Ro=ro, utau0=UTAU0[reb])
        print("\n%s" % p["name"], flush=True)
        status, fine, two = S.run_point("rotch", S.published_rotating_case, p)
        print("  status: %s" % status, flush=True)
        if ro == 0.0:
            assert status == "ok"
            base[reb] = fine["fr"]["unstable"] ** 0.5
        else:
            table.append((reb, ro, status, fine))
    print("\nu_tau over the non-rotating u_tau0 (model u_tau0/U_b: %s)"
          % ", ".join("Re_b %d: %.6f" % kv for kv in base.items()))
    print("%5s %7s %-9s %8s %8s %8s %-12s %s" % ("Re_b", "Ro", "wall", "ours", "paper", "diff", "status", "verdict"))
    n_ok = 0
    for reb, ro, status, fine in table:
        for wall, ref in zip(("unstable", "stable"), READ[(reb, ro)]):
            if not fine["ok"]:
                print("%5d %7.4f %-9s %8s %8.3f %8s %-12s MISS" % (reb, ro, wall, "-", ref, "-", status))
                continue
            v = fine["fr"][wall] ** 0.5 / base[reb]
            ok = status == "ok" and abs(v - ref) <= 0.02
            n_ok += ok
            print("%5d %7.4f %-9s %8.3f %8.3f %+8.3f %-12s %s" % (reb, ro, wall, v, ref, v - ref, status,
                                                                "pass" if ok else "MISS"))
    print("\nwithin the pass line: %d of 12" % n_ok)
