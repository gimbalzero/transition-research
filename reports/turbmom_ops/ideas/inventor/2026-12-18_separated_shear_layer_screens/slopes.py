# post hoc descriptive (SEEN): linear fit l_pk = a + b*xi over the early separated layer, against the closure's own
# ML growth G*dU/Uc (mean over the same stations). Parses the logs written by screens_ssl.py and s5.py.
import re, numpy as np
G = 0.00777
def fit(xs, ls, gs, tag):
    b, a = np.polyfit(xs, ls, 1); print(f"{tag}: slope b {b:.4f}, intercept a {a:.4f} (at xi=0); closure ML slope {np.mean(gs):.4f}; ratio {b/np.mean(gs):.2f}")
L = open("screens_ssl.log").read()
st = re.findall(r"x/H\s+([\d.]+): .*?l_pk ([\d.]+); l_pk/delta_h [\d.]+; dU ([\d.]+) Uc ([\d.]+)", L)
st = [(float(x), float(l), G*float(d)/float(u)) for x, l, d, u in st if float(x) <= 4.0]
fit([s[0] for s in st], [s[1] for s in st], [s[2] for s in st], "D&S alpha 0, x/H 1-4")
hu = re.findall(r"hump x/c ([\d.]+): l_pk/c ([\d.]+); dU ([\d.]+) Uc ([\d.]+); xi ([\d.]+)", L)
fit([float(h[4]) for h in hu], [float(h[1]) for h in hu], [G*float(h[2])/float(h[3]) for h in hu], "hump x/c 0.8-1.0")
cs = re.findall(r"curved step x/H ([\d.]+): l_pk/H ([\d.]+); dU ([\d.]+) Uc ([\d.]+); xi ([\d.]+)", L)
cs = [c for c in cs if float(c[0]) <= 3.0]
fit([float(h[4]) for h in cs], [float(h[1]) for h in cs], [G*float(h[2])/float(h[3]) for h in cs], "curved step x/H 1-3")
S = open("s5.log").read()
a6 = re.findall(r"D&S a6 x ([\d.]+): .*?l_pk ([\d.]+);.*?dU ([\d.]+) Uc ([\d.]+)", S)
fit([float(h[0]) for h in a6], [float(h[1]) for h in a6], [G*float(h[2])/float(h[3]) for h in a6], "D&S alpha 6, x/H 1-5")
kr = re.findall(r"Krank x ([\d.]+): .*?l_pk ([\d.]+);.*?dU ([\d.]+) Uc ([\d.]+)", S)
fit([float(h[0])-0.2 for h in kr], [float(h[1]) for h in kr], [G*float(h[2])/float(h[3]) for h in kr], "Krank hill x/H 0.5-3")
