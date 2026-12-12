"""R108 controls (tool rows on the 29 hills, by cluster with the cluster bootstrap): exact closure (E = 0 by
construction), zero stress (E = E_N = 1), thin-layer (N = 0 with the DNS R12), and the Boussinesq oracle with its
mask-sensitivity table (0.1, 0.2, 0.3, 0.5). If the oracle's recirculation E exceeds 1, it is stated that it is worse
than no stress at all there. Coleman is not covered by the tool's hill cell rule; no Coleman control rows. Screen-grade.
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as CM  # noqa: E402
TS = CM.TS

sys.path.insert(0, os.path.join(CM.DATA, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402


def zero(ctx):
    z = np.zeros_like(ctx["y"])
    return {"N": z, "R12": z}


def thin(ctx):
    return {"N": np.zeros_like(ctx["y"]), "R12": ctx["uv"]}


def boot(per, reg, key):
    byg = {}
    for name, st in per[reg]:
        if np.isfinite(st[key]):
            byg.setdefault(CM.hill_group(name), []).append(st[key])
    return CM.bootstrap_median(byg)


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    print(cd.header())
    print("# R108 controls: exact, zero-stress, thin-layer and oracle rows on the hills, by cluster")
    names = read_phx.cases()
    cl = CM.hill_clusters(names)
    for cname, nm in cl.items():
        cases = [(n, read_phx.case(n)["columns"]) for n in nm]
        for label, clo, allow in (("exact", CM.exact_closure, True), ("zero stress", zero, False),
                                  ("thin-layer N=0", thin, True), ("oracle mask 0.1", TS.boussinesq_oracle, True)):
            v, per = TS.graded(cases, clo, allow_dns_stresses=allow)
            for reg in ("shear", "recirc"):
                m, lo, hi = boot(per, reg, "E")
                mN, loN, hiN = boot(per, reg, "E_N")
                extra = ""
                if label.startswith("oracle") and reg == "recirc" and np.isfinite(m) and m > 1:
                    extra = "  -> WORSE THAN NO STRESS AT ALL (E > 1)"
                print(f"{cname} {label} {reg}: E {m:.3f} [{lo:.3f}, {hi:.3f}]; E_N {mN:.3f} [{loN:.3f}, {hiN:.3f}]; "
                      f"coverage {v[reg]['coverage']:.2f}; verdict {v[reg]['verdict']}{extra}")
        tab = TS.oracle_mask_sensitivity(cases)
        for f, d in tab.items():
            print(f"{cname} oracle mask {f}: " + "  ".join(
                f"{reg}: {q[0]} (E {q[1]:.3f}, E_N {q[2]:.3f}, coverage {q[3]:.2f}, cases {q[4]})" for reg, q in d.items()))


if __name__ == "__main__":
    main()
