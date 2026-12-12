"""Audition 9, post-hoc diagnostic (run after the kill verdict; not part of the declared test): the declared fit put C1 on
its bound (6.0). Does the Couette-core trend change sign for other constants, e.g. textbook LRR-IP (C1 1.8, C2 0.6)
with several C_L, or with the C1 bound lifted?"""
import importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location("a9", "a9_i17_ellrelax.py"); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
d = m.lm("100PI"); H = m.hj(2000)
for prm in ((1.8, 0.6, 0.1), (1.8, 0.6, 0.2), (1.8, 0.6, 0.4), (1.22, 0.6, 0.25), (3.0, 0.3, 0.2), (10.0, -0.3, 0.075), (20.0, -0.6, 0.075)):
    c = [m.tk_pred(d, prm, q) for q in (0.3, 0.6, 0.97)]; h = [m.tk_pred(H, prm, q) for q in (0.2, 0.5)]
    print(f"C1 {prm[0]}, C2 {prm[1]}, C_L {prm[2]}: Couette LM 100pi tau/k at y/h 0.3/0.6/0.97 = {c[0]:.3f}/{c[1]:.3f}/{c[2]:.3f} "
          f"(measured 0.195/0.212/0.229), rise {c[2] - c[0]:+.3f}; HJ 2000 at 0.2/0.5 = {h[0]:.3f}/{h[1]:.3f} (0.250/0.254)")
