"""Arithmetic behind ../page.md: published numbers turned into wall units, and the judge's example of a dying set.  Under a second."""
import math

print("five motions of one box (Viswanath 2007, table 1): friction, largest over smallest", round((68.6 / 66.3) ** 2, 4))
S, Re, al, ga = 1.809, 127.705, 0.577, 1.150                 # Waleffe 2003, eq. 28 and the line below: Couette, lowest speed over all boxes
h = math.sqrt(S * Re)
print(f"Couette: wall to middle {h:.2f}, length {2 * math.pi / al * h:.0f}, width {2 * math.pi / ga * h:.0f}, speed at the middle {Re / h:.2f} (wall units)")
Re, al, ga = 244.36, 0.5074, 1.3165                          # eq. 30: channel; unit = half the distance from wall to centre line
h = math.sqrt(2 * Re)
print(f"channel: wall to middle {2 * h:.2f}, length {2 * math.pi / al * h:.0f}, width {2 * math.pi / ga * h:.0f}")

# two-branch map with escape, slopes a, b; quantity = which branch.  Exact average over survivors against sums over motions with weight 1/|L - 1|
for a, b in ((2.5, 6.0), (1.6, 8.0)):
    exact = (1 / b) / (1 / a + 1 / b)
    allp, one = [0.0, 0.0], None
    for n in range(1, 121):
        t = [(math.comb(n, m) / (a ** (n - m) * b ** m - 1), m / n) for m in range(n + 1)]
        one = (sum(w for w, _ in t), sum(w * q for w, q in t))
        allp[0] += one[0]
        allp[1] += one[1]
    print(f"slopes {a}, {b}: exact {exact:.4f}, all periods to 120 {allp[1] / allp[0]:.4f}, the longest period alone {one[1] / one[0]:.4f}")
