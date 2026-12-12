"""POST-HOC DIAGNOSTIC for T14 (requested by the coordinator with the GO; not a frozen test). Screen-grade.
Where each maximum asymmetry sits in the quadrant (-1 < y, z < 0; walls at -1, duct centre planes at 0):
  corner   : both distances from the walls < 0.2 h  (y, z < -0.8)
  near-wall: one distance < 0.2 h
  bisector : within 0.1 h of a centre plane (y or z > -0.1), i.e. near the wall bisectors of the full duct
  core     : otherwise
and the rms of each measure over each zone, normalised as in T14."""
import os
import numpy as np
import cs_data as cd


def zone(y, z):
    if y < -0.8 and z < -0.8:
        return "corner"
    if y < -0.8 or z < -0.8:
        return "near-wall"
    if y > -0.1 or z > -0.1:
        return "bisector"
    return "core"


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    for re in (150, 227, 519, 1055):
        d = np.load(os.path.join(cd.D, "square_duct_dns", f"duct_Retau{re}.npz"))
        g = d["y"]
        Z, Y = np.meshgrid(g, g, indexing="ij")  # file: z varies slowest -> arrays [i_z, i_y]
        zn = np.vectorize(zone)(Y, Z)
        out = [f"Re_tau {re}:"]
        for name, A, B, norm in (("U", d["U_ub"], d["U_ub"].T, np.nanmax(d["U_ub"])),
                                 ("S", d["V_ub"], d["W_ub"].T, np.nanmax(np.abs(np.r_[d["V_ub"].ravel(), d["W_ub"].ravel()]))),
                                 ("uv", d["uv"], d["uw"].T, np.nanmax(np.abs(d["uv"])))):
            D = np.abs(A - B) / norm
            if not np.isfinite(D).any():
                out.append(f"{name}: n/a")
                continue
            i = np.nanargmax(D)
            zi, yi = np.unravel_index(i, D.shape)
            rms = {k: np.sqrt(np.nanmean(D[zn == k] ** 2)) for k in ("corner", "near-wall", "bisector", "core")}
            out.append(f"{name}: max {D.flat[i]:.3g} at (y,z)=({g[yi]:.3f},{g[zi]:.3f}) [{zn[zi, yi]}]; rms by zone " +
                       ", ".join(f"{k} {v:.3g}" for k, v in rms.items()))
        print("\n   ".join(out))


if __name__ == "__main__":
    main()
