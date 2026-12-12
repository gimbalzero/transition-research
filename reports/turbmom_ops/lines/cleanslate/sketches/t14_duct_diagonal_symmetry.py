"""cleanslate T14 (row A7, statistical symmetry; with A35, the convergence of the averages), frozen in amendment 27.
Screen-grade. Blind to values: only the npz keys and shapes were looked at.

Data: data/square_duct_dns/duct_Retau{150,227,519,1055}.npz (Pirozzoli et al. 2018), mean fields on one quadrant,
folded by the authors "using the duct symmetries". The square duct is also symmetric under the diagonal reflection
y <-> z, under which U(y,z) = U(z,y), V(y,z) = W(z,y), uv(y,z) = uw(z,y).
NOT TESTABLE outcome: if the files were folded over the diagonal too, the asymmetry is at round-off; declared if the
U asymmetry is below 1e-10.
Statistics (on the shared grid, transposing the quadrant arrays):
  a_U  = max |U(y,z) - U(z,y)| / max U            (streamwise mean, bulk units)
  a_S  = max |V(y,z) - W(z,y)| / max(|V|, |W|)    (secondary flow, the stringent one; skipped where not available)
  a_uv = max |uv(y,z) - uw(z,y)| / max |uv|
Pass (A7 holds to the resolution of the averages): a_U <= 0.005, a_S <= 0.10, a_uv <= 0.05 in every case.
Fail: a_U >= 0.015 or a_S >= 0.30 or a_uv >= 0.15 in any case. Otherwise partial.
Also reported: the rms versions, and whether the asymmetry falls with Re (longer averaging is not known).
Resolution: not applicable (pointwise on one grid); max statistics also reported excluding the outermost row/column.
"""
import os
import numpy as np
import cs_data as cd


def main():
    print(cd.header())
    print("# T14: are the square-duct statistics symmetric under y <-> z? (A7)")
    ok, fail, notest = True, False, True
    for re in (150, 227, 519, 1055):
        d = np.load(os.path.join(cd.D, "square_duct_dns", f"duct_Retau{re}.npz"))
        assert np.allclose(d["y"], d["z"]), "grids differ"
        U, V, W, uv, uw = d["U_ub"], d["V_ub"], d["W_ub"], d["uv"], d["uw"]
        # arrays are indexed [i_z, i_y] or [i_y, i_z]; the diagonal swap is a transpose either way
        dU = np.abs(U - U.T)
        aU = np.nanmax(dU) / np.nanmax(U)
        has_s = np.isfinite(V).any() and np.isfinite(W).any()
        aS = np.nanmax(np.abs(V - W.T)) / max(np.nanmax(np.abs(V)), np.nanmax(np.abs(W))) if has_s else np.nan
        auv = np.nanmax(np.abs(uv - uw.T)) / np.nanmax(np.abs(uv))
        inner = (slice(1, -1), slice(1, -1))
        aUi = np.nanmax(dU[inner]) / np.nanmax(U)
        rU = np.sqrt(np.nanmean(dU ** 2)) / np.nanmax(U)
        rS = (np.sqrt(np.nanmean((V - W.T) ** 2)) / max(np.nanmax(np.abs(V)), np.nanmax(np.abs(W)))) if has_s else np.nan
        print(f"Re_tau {re}: a_U {aU:.2e} (inner {aUi:.2e}, rms {rU:.2e})  a_S {aS:.3f} (rms {rS:.3f})  a_uv {auv:.3f}"
              + ("" if has_s else "  [secondary flow not available]"))
        notest &= aU < 1e-10
        ok &= aU <= 0.005 and auv <= 0.05 and (not has_s or aS <= 0.10)
        fail |= aU >= 0.015 or auv >= 0.15 or (has_s and aS >= 0.30)
    if notest:
        v = "NOT TESTABLE (files folded over the diagonal)"
    else:
        v = "PASS" if ok else ("FAIL" if fail else "PARTIAL")
    print(f"VERDICT T14 (screen-grade): {v}")


if __name__ == "__main__":
    main()
