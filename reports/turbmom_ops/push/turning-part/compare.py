"""python compare.py DIR RIVALS_BOX.json : the checks on my own made-up boxes. Lines below were written before the runs. Prints differences and errors; the turning of the Gaussian box beyond lag 4 is NOT printed.
linear  each nudge: turning column against exact linear motion for that nudge (nonzero, both signs). Pass: rms miss < 2% of rms value at the last lag, slope 0.98 to 1.02.
carry   uniform flow added. Pass: change of every reading's area < 0.0003 (a fifth of the bar aimed at), in every field and size.
start   Gaussian box, turning summed over lags 1 to 2 (the sum plan.md uses) and 1 to 4 against the paper's v sigma t^3/18. Pass: within 3 standard errors + the change from the paper's own next guess (form ii). 'Resolved' if the known value is > 3 standard errors.
same    Gaussian box: area of the direction reading, nudge's answer minus two-time average (equal at any age for a Gaussian start). Pass: within 3 standard errors.
paired  half step, half S, N 128: largest mean change of the turning area over 4 fields; it widens every interval. Pass: < 0.0010. For the sum over lags 1 to 2: < 10% of the paper's value."""
import glob, json, sys
import numpy as np
D, J = sys.argv[1], json.load(open(sys.argv[2])); NM = ("2.5-5", "5-8", "8-12.7"); t = np.linspace(0, .48, 11); w = np.full(11, .048); w[[0, -1]] /= 2; bad = 0
def load(k): f = sorted(glob.glob("%s/%s_*.npz" % (D, k))); z = [np.load(x) for x in f if ".tmp." not in x]; return {q: np.concatenate([x[q] for x in z]) for q in z[0].files}
def say(ok, *a):
    global bad; bad += not ok; print(*a, "pass" if ok else "FAIL")
z = load("lin"); x, y = z["G"][:, -1, 3], z["L"][:, -1, 3]
for j in range(3): s = (x[:, j] @ y[:, j]) / (y[:, j] @ y[:, j]); m = np.sqrt(((x[:, j] - y[:, j])**2).mean() / (y[:, j]**2).mean()); say(m < .02 and abs(s - 1) < .02, "linear  %-7s %d nudges, %d with a positive turning: slope %.4f, rms miss %.1e " % (NM[j], len(x), (y[:, j] > 0).sum(), s, m))
z = load("car"); a = lambda q: np.einsum("nlrj,l->nrj", z[q], w) / (z["B"].transpose(0, 2, 1) @ w)[:, None]; d = np.abs(a("Gv") - a("G")).max(0); e = np.abs(z["Bv"] - z["B"]).max() / z["B"][:, 0].min()
for j in range(3): say(d[1:, j].max() < 3e-4, "carry   %-7s %d fields, largest change of the area: direction %.1e, xy %.1e, turning %.1e " % (NM[j], len(z["G"]), *d[1:, j]))
print("        unsheared curve: largest change %.1e of its start" % e)
z = load("gau"); n = len(z["G"]); V = z["LB"].mean(0) / z["LB"][:, 0].mean(0); K = z["B"].mean(0); beta = K / K[0] / V; se = lambda v: v.std(0, ddof=1) / n**.5
T = z["G"][:, :, 3]; T1 = T - beta * (z["L"][:, :, 3] - J["exp"] * K[0] * np.array(J["one"])); K0 = K[0]
for j in range(3):
  for s in (slice(1, 3), slice(1, 5)):
    c = J["box"][NM[j]]; v = V[:, j]; kn = (v * c["sigma"] * t**3 / 18)[s].sum(); g2 = np.array(c["ii"])[s].sum(); m = (T1[:, s, j].sum(1) / K0[j]); e = se(m); r = abs(m.mean() - kn)
    say(r < 3 * e + abs(g2 - kn), "start   %-7s %d draws, sum over lags 1-%d: known %.2e, next guess %.2e, standard error %.1e, miss %+.1f errors; %s " % (NM[j], n, s.stop - 1, kn, g2, e, (m.mean() - kn) / e, "resolved" if kn > 3 * e else "NOT resolved"))
Kq = z["QB"].mean(0)
for j in range(3):
    A = lambda q, l, k: ((z[q][:, :, 1, j] - beta[:, j] * z[l][:, :, 1, j]) @ w) / (K[:, j] @ w)
    d = A("G", "L", K) - A("Q", "Lu", K); u = (z["B"][:, :, j] @ w - z["QB"][:, :, j] @ w) / (K[:, j] @ w); say(abs(d.mean()) < 3 * se(d), "same    %-7s direction: nudge minus two-time %+.4f +- %.4f; unsheared area %+.3f +- %.3f " % (NM[j], d.mean(), se(d), u.mean(), se(u)))
print("scatter of one draw of the area, turning: as read / nudge's known part taken out;  xy as read (pilot of set A: .0098 .0050 .0034)")
for j in range(3):
    q = lambda X: ((X[:, :, j] @ w) / (K[:, j] @ w)).std(ddof=1); print("        %-7s %.4f / %.4f;  xy %.4f / %.4f" % (NM[j], q(T), q(T1), q(z["G"][:, :, 2]), q(z["G"][:, :, 2] - beta * z["L"][:, :, 2])))
b = load("base"); W = {}
for k in ("step", "shear", "grid"):
    p = load(k); f = lambda x: np.einsum("nlj,l->nj", x["G"][:, :, 3], w) / (x["B"].transpose(0, 2, 1) @ w); d = f(p) - f(b)
    for j in range(3): m, e = d[:, j].mean(), d[:, j].std(ddof=1) / 2; W[NM[j]] = max(W.get(NM[j], 0), abs(m)); say(abs(m) < 1e-3, "paired  %-5s %-7s mean change of the turning area %.1e, its error %.1e " % (k, NM[j], abs(m), e))
    f = lambda x: x["G"][:, 1:3, 3].sum(1) / x["B"][:, 0]; d = f(p) - f(b)
    for j in range(3): m, kn = abs(d[:, j].mean()), J["box"][NM[j]]["sigma"] * (t[1:3]**3).sum() / 18; say(m < .1 * kn, "paired  %-5s %-7s mean change of the sum over lags 1-2 %.1e, a share %.3f of about %.1e " % (k, NM[j], m, m / kn, kn))
json.dump(W, open("widen.json", "w"), indent=1); print("ALL PASS" if not bad else "%d FAILED" % bad)
