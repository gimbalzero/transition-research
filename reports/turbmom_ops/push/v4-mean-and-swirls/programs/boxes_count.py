"""Counting for boxes.md: errors at the size ratios and cost against speed. Estimates only; nothing timed, no flow. python boxes_count.py"""
import math
print("ratio        far larger left out: r^-2        far smaller left out: stress b^(-4/3)   with a made-up join (flat below 1/y)")
for r in (2, 4, 8, 16, 32): print("%5d %22.3f %34.3f %30.3f" % (r, r**-2., r**(-4/3), .75*r**(-4/3)/1.75))
OPS, STAGE, RATE, T = 530, 3, 1e9, 50.                           # few-and-rest, section 4 (operations a point and stage; operations a second; time in h/u_tau)
def cost(Re, B, b, y0=60., V=5., cfl=.5):                        # box j: heights y_j to 2 y_j, width B y_j, spacing y_j/b; motion relative to the box V u_tau
    n = 2*B*B*b**3/2; J = max(1, math.ceil(math.log2(Re/y0))); own = steps = tree = 0.
    for j in range(J):
        s = T*(Re/y0)/2**j*b*V/cfl; steps += n*s; own += n*T*b*V/cfl; tree += n*s*4**(J-1-j)
    k = OPS*STAGE/RATE/3600; return J, n*J, steps*k, own*k, tree*k
print("\nB = b = 8, core hours (counts)\n Re_tau  boxes  points     all in step   each its own time   every patch its own box   full simulation (few-and-rest)")
for Re, full in ((180, "21"), (1000, "6 600"), (5000, "1.4 million"), (50000, "-")): c = cost(Re, 8, 8); print("%7d %5d %9.1e %11.2f %16.3f %24.1f %22s" % (Re, *c, full))
print("\nRe_tau 1000, all in step:"); [print("  B = %2d, b = %2d: %.3g core hours" % (B, b, cost(1000, B, b)[2])) for B, b in ((4, 4), (8, 8), (8, 16), (16, 16), (16, 32))]
