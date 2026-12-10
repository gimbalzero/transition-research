"""Result 97 Part B.1 (reports/turbmom_results/R97.md): a-priori comparison, no solve. K2's wall-normal share
Phi = 1/2 / (1 + 0.175 Lambda/y) against the DNS v2/k, and (3/2) Phi against B = L_nu/Lambda, at the y/Lambda of
the channel DNS with the true dissipation (read from the committed D27 log).
    python validation/turbmom_r97_apriori.py -> .log"""
import numpy as np
import turbmom_r97_common as M

SRC = M.ROOT / "validation" / "turbmom_d27_blocking_ratio_true_dissipation.log"


def read():
    out, cur, yh = {}, None, None
    for line in SRC.read_text().splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "y/h" and yh is None:
            yh = np.array(t[1:], float)
        elif t[0] == "channel" and len(t) == 2:
            cur = t[1]; out[cur] = {}
        elif line.startswith("Couette"):
            break
        elif cur is not None:
            if t[0] == "y/Lambda":
                out[cur]["yl"] = np.array(t[1:], float)
            elif t[0] == "B":
                out[cur]["B"] = np.array(t[3:], float)
            elif t[0] == "v2/k":
                out[cur]["v2k"] = np.array(t[1:], float)
    return yh, out


if __name__ == "__main__":
    log = M.Log(__file__)
    yh, d = read()
    sel = (yh >= 0.1 - 1e-9) & (yh <= 0.9 + 1e-9)
    log(f"RESULT 97 Part B.1: a priori, K2 Phi = {M.PHI_INF} / (1 + {M.XI_H} Lambda/y) at the DNS y/Lambda "
        "(channel, true dissipation; source validation/turbmom_d27_blocking_ratio_true_dissipation.log)")
    for re in ("2000", "950", "550"):
        c = d[re]
        phi = M.PHI_INF / (1 + M.XI_H / c["yl"])
        log(f"channel {re}{' (primary)' if re == '2000' else ' (listed)'}")
        log("  y/h          " + " ".join(f"{v:6.2f}" for v in yh[sel]))
        log("  y/Lambda     " + " ".join(f"{v:6.3f}" for v in c["yl"][sel]))
        log("  v2/k DNS     " + " ".join(f"{v:6.3f}" for v in c["v2k"][sel]))
        log("  Phi K2       " + " ".join(f"{v:6.3f}" for v in phi[sel]))
        e1 = 100 * (phi[sel] / c["v2k"][sel] - 1)
        log("  Phi/v2k-1 %  " + " ".join(f"{v:+6.1f}" for v in e1))
        log("  B DNS        " + " ".join(f"{v:6.3f}" for v in c["B"][sel]))
        log("  1.5 Phi      " + " ".join(f"{v:6.3f}" for v in 1.5 * phi[sel]))
        e2 = 100 * (1.5 * phi[sel] / c["B"][sel] - 1)
        log("  1.5Phi/B-1 % " + " ".join(f"{v:+6.1f}" for v in e2))
        log(f"  max |error|: Phi vs v2/k {np.max(np.abs(e1)):.1f}%, 1.5 Phi vs B {np.max(np.abs(e2)):.1f}%")
    log.save()
