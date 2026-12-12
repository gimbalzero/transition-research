"""I13 step 1, information only (not the declared test): c fixed at the a-priori 0.75, C refit on the channel."""
import numpy as np
exec(open("i13_step1.py").read().split("flows = {")[0])
flows = {"channel": channel(), "pipe": pipe(), "couette": couette()}
yc, Uc, kc, tc, mc = flows["channel"]
fit_pts = np.linspace(0.1, 0.6, 26); Ld = np.interp(fit_pts, yc, Lnu_data(yc, Uc, kc, tc))
for vi, vname in enumerate(("G", "M")):
    c = 0.75; l = model(yc, Uc, kc, mc, c, fit_pts)[vi]; C = np.exp(np.mean(np.log(Ld) - np.log(l)))
    print(f"variant {vname}, c 0.75: C {C:.4f}; channel fit-range L_pred/L_data {np.round((C * l / Ld)[::5], 3).tolist()}")
    for fl, pts in (("channel", [0.7, 0.9]), ("pipe", [0.3, 0.7, 0.9]), ("couette", [0.3, 0.5, 0.7])):
        y, U, k, tau, mode = flows[fl]
        L = C * model(y, U, k, mode, c, np.array(pts))[vi]; D = np.interp(pts, y, Lnu_data(y, U, k, tau))
        print(f"   {fl:8s} at {pts}: L_pred/L_data {np.round(L / D, 3).tolist()}")
