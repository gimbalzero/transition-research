"""Counting for carriers.md: which waves along the walls are the largest member of some trio? python carriers_count.py"""
import numpy as np
for M in (6, 12, 24):                                           # waves (a, b), a, b integers, 0 < |k| <= M; size = 1/|k|
    W = [(a, b) for a in range(-M, M+1) for b in range(-M, M+1) if 0 < a*a+b*b <= M*M]; s = {w: w[0]**2 + w[1]**2 for w in W}
    big = [w for w in W if any((-w[0]-p[0], -w[1]-p[1]) in s and s[p] > s[w] and s[(-w[0]-p[0], -w[1]-p[1])] > s[w] for p in W)]
    rest = [w for w in W if w not in set(big)]; print("cut %2d: %4d waves, %4d are the largest member of some trio (%.2f); the others have |k|/cut from %.2f" % (M, len(W), len(big), len(big)/len(W), min(s[w] for w in rest)**.5/M))
    still = sum(1 for w in big if w[0] == 0); print("         of the %d streak waves (constant along the stream) %d are" % (2*M, still))
for n, name in ((2., "energy the same in each factor of size (near a wall, a claim)"), (4/3, "k^(-5/3), endless flow")):
    print("%-66s share of squared strain from carriers more than r times larger = r^-%.2f: a tenth at r = %.1f" % (name, n, 10**(1/n)))
