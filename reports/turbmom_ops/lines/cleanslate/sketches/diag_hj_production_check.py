"""POST-HOC CHECK (review input): does the Hoyas-Jimenez channel k-budget production equal -uv dU+/dy+ from the
profile file (uv col 11, -Omega_z col 7)? T10 took S = P/(-uv) from the budget; D52 found a Hoyas Couette budget whose
production is 35-40% low. Screen-grade."""
import os
import numpy as np
import cs_data as cd


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC CHECK, SCREEN-GRADE"))
    for re in (550, 950, 2000):
        b = os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}")
        p = cd._num(b + ".prof", 17)
        kb = cd._num(b + ".bal.kbal", 10)
        S = p[:, 6] if np.median(p[:, 6]) > 0 else -p[:, 6]
        Pp = np.abs(p[:, 10]) * S
        r = kb[:, 3] / Pp
        m = (p[:, 1] >= 30) & (p[:, 0] <= 0.8)
        print(f"Re_tau {re}: budget production / (-uv dU/dy) over y+>=30, y/h<=0.8: median {np.median(r[m]):.4f}, "
              f"range {r[m].min():.4f}-{r[m].max():.4f}")


if __name__ == "__main__":
    main()
