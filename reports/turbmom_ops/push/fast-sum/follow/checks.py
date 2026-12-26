"""Two checks of plan.md section 5 on the first user. usage: checks.py <checkout> same      (the bench's own search against v2_follow, energy and largest <uv>, both through the row guard)
                                                               checks.py <checkout> tracks <state file> <state file>   (are two saved paths bit-identical?)"""
import sys
if sys.argv[2] == "tracks":
    import pickle; import numpy as np
    a, b = (pickle.load(open(f, "rb")) for f in sys.argv[3:5]); print("states", len(a["track"]), len(b["track"]), "| tracks identical:", a["track"] == b["track"], "| last U and R identical:", np.array_equal(a["U"], b["U"]) and np.array_equal(a["R"], b["R"])); raise SystemExit
sys.argv = [sys.argv[0], sys.argv[1], "6"]; exec(open(__file__.replace("checks.py", "trial.py")).read().split("(U, R, q, m, ok), h, n = solved(False")[0])
(U, R, q, m, ok), h, n = solved(False, U, R, q); (U, R, q, m, ok), h, n = solved(True, U, R, q, line=1e-7); mine = (m["energy"], m["share"], len(h))
U, R = Go.start(ch, 6.0); find = B.Search(ch, B.Form1c(), s, Q1)
with guard.solve("plane", Re_tau=20) as g:
    U, R, look, ok1 = find.settle(U, R, 0.01, 200, 1.0, 0.1, still=1e-3, top=.2); U, R, look, ok1 = find.mix(U, R, .2, 80, still=1e-6); g.result(Re_tau=20, Re_b=float(ch.w @ (ch.phi @ U) / 2 * 20))
guard.close(); print(f"follow: settled {ok}, last stage {mine[2]} evaluations; bench: settled {ok1}, {look['n']} rounds; energy differs by {abs(mine[0] / look['energy'] - 1):.1e}, largest <uv> by {abs(mine[1] / look['uv'] - 1):.1e}")
