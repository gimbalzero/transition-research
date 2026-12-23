"""R = -1 pilot (reports/turbmom_ops/b1d/v2_hst_pilots.md): what follows from its printed lines alone, and the start against the published state.
No sealed file is read. Units: S = 1, Lz = 1, so nu = 1/1000."""
import numpy as np

nu, kmax = 1e-3, min(2 * np.pi * ((m - 1) // 3) / l for m, l in zip((160, 112, 56), (3, 2, 1)))
print("1. Omega/S for R = -1 by Omega_3 = -R S/2: %+.2f; mean vorticity in the inertial frame, (2 Omega - S)/S: %+.2f" % (.5, 2 * .5 - 1))
eps = nu**3 * (kmax / 8.08)**4
print(f"2. Mean dissipation over S t 100 to 400 from the printed k_max eta 8.08 (k_max {kmax:.1f}/Lz): {eps:.1e} S^3 Lz^2")
print("3. Steps per shear time between the printed (S t, step) pairs; 20 is the largest step allowed (S dt = 0.05)")
pts = [(0, 0), (32.72, 1964), (69.79, 4096), (102.79, 5656), (183.70, 7307), (339.50, 10423), (400., 11633)]
for (a, i), (b, j) in zip(pts, pts[1:]):
    print(f"   S t {a:6.1f} to {b:6.1f}: {(j - i)/(b - a):5.1f}")
k0, kp = .05, 12.
e0 = 2 * nu * k0 * 5 / 4 * kp**2                          # E ~ k^4 exp(-2 (k/kp)^2): mean of k^2 is 5/4 kp^2 (continuum)
print(f"4. Start: k {k0}, dissipation {e0:.4f}, S k/eps {k0/e0:.1f}, Re_lambda {np.sqrt(20/3)*k0/np.sqrt(nu*e0):.0f}")
ep = .055 / 4                                             # published R = 0 run at S Lz^2/nu 2000 as quoted on the code page, read as units with Lz = 2
print(f"   published stationary R = 0 run (S Lz^2/nu 2000): dissipation {ep:.4f}, with S q^2/eps 6.8 to 7.7: k {6.8/2*ep:.3f} to {7.7/2*ep:.3f}")
print(f"   the pilot's mean dissipation is {ep/eps:.0f} times smaller than that, and {e0/eps:.0f} times smaller than its own start")
print("5. Reynolds number S d^2/nu of the box, d = span, gradient side, cube root of the volume: " + ", ".join(f"{d*d/nu:.0f}" for d in (1, 2, 6**(1/3))))
print("6. Rough cost at R = -1 of a higher Reynolds number, grid ~ Re^(3/4), from 0.39 s per step at 1.49 M points (code page) and 97 steps per shear time (R = 0 pilot so far)")
for Re in (2000, 3000):
    g = (Re / 1000)**.75
    pts_, st = 160 * 112 * 56 * g**3, 97 * g
    s = .39 * pts_ / (144 * 144 * 72)
    print(f"   S Lz^2/nu {Re}: {pts_/1e6:.1f} M points, {st:.0f} steps per shear time, {s:.1f} s per step: 400 shear times {400*st*s/86400:.1f} machine-days, 3100 {3100*st*s/86400:.0f}")
print("7. Whole campaigns: 4 cores, 0.26 s per step and 97 steps per shear time for A1 at S Lz^2/nu 1000 (seconds from the code page, steps from the R = 0 pilot so far); grid ~ Re^(3/4)")
print("   A1, A2 (2.15 x), A1c and Ec (0.21 x each), E; 3100 shear times each; two pilots of 400")
for Re in (1000, 2000, 3000):
    g = (Re / 1000)**.75
    day = .26 * 97 * g**4 / 86400
    print(f"   S Lz^2/nu {Re}: E as dear as A1 {day*(3100*4.57+800):.1f} machine-days, E twice as dear {day*(3100*(4.57+1.21)+1200):.1f}; R = 0 part alone (A1, A2, A1c) {day*3100*3.36:.1f}")
print("8. Waves uniform along the stream (kx = 0) at R = -0.5: growth rate / S = sqrt(-R (1+R)) kz/k - k^2/(S/nu), box 3:2:1, one wave across the span")
for Re in (79, 500, 1000):
    print(f"   S Lz^2/nu {Re}: " + ", ".join(f"{n} across the gradient {.5/np.sqrt(1 + (n/2)**2) - 4*np.pi**2*(1 + (n/2)**2)/Re:+.2f}" for n in (0, 1, 2)))
print("9. R = -1 in the source's own box, a cube of side d. k 0.012 and dissipation 0.004 (S d)^2, S^3 d^2 read by eye from the source's figure 6 (S d^2/nu 12000) and kept for the others")
print("   grid for k_max eta 1.65; seconds per step from the code page; steps per shear time from the R = 0 pilot, scaled by spacing and velocity; units: A1 + E 2, A2 2.15, coarse 0.42; four pilots of 400")
for Re in (6000, 9200, 12000):
    eta = (Re**-3. / .004)**.25
    N = int(np.ceil(1.65 / eta * 3 / (2 * np.pi) / 4) * 4)
    s, st = .39 * N**3 / (144 * 144 * 72), 97 * (N / 56) * np.sqrt(.012 / .05)
    run = 3100 * st * s / 86400
    pil = 400 * st * s / 86400
    print(f"   S d^2/nu {Re} ({Re/4600:.1f} x threshold): {N}^3, {st:.0f} steps per shear time, {s:.1f} s per step; one pilot {pil:.1f}, one run {run:.1f}, campaign {4.57*run + 4*pil:.0f} machine-days; "
          f"wall time with every run in four pieces on separate machines {pil + 2.15*run/4:.0f} days; Re_lambda {np.sqrt(20/3)*.012*np.sqrt(Re/.004):.0f}")
print("10. R = -1 pilot: if the dissipation falls as exp(-t/T) over the 300 recorded shear times, mean 3.6e-5 and fluctuation 1.03e-4 give")
from scipy.optimize import brentq
r = lambda T: np.sqrt((T / 2 * (1 - np.exp(-600 / T))) / 300 - (T / 300 * (1 - np.exp(-300 / T)))**2) / (T / 300 * (1 - np.exp(-300 / T))) - 1.03e-4 / eps
T = brentq(r, 3, 200)
print(f"   T = {T:.0f} shear times; dissipation at S t 100 {eps/(T/300*(1-np.exp(-300/T))):.1e}, {100*eps/(T/300*(1-np.exp(-300/T)))/e0:.0f}% of the start's")
print("11. R = 0 pilot: section 5's length, (time per independent sample, at least 20) x (1.25 x fluctuation / target)^2; in brackets the same with the measured time, for information")
need = {}
for name, sd, t, target in (("b11", .0625, 3.8, .006), ("b22", .0426, 3.6, .005), ("b12", .0334, 2.0, .003), ("rapid 11-22", .254, .8, .007), ("rapid 33", .0334, 3.4, .005), ("rapid 12", .161, 1.1, .005)):
    need[name] = 20 * (1.25 * sd / target)**2
    print(f"   {name:12s} {need[name]:7.0f}  ({need[name]*t/20:5.0f})")
print(f"   largest {max(need.values()):.0f}; cap 4000")
st, s = 101.6, 3300 / (40607 - 26910)
print(f"   cost on 4 cores: {st:.0f} steps per shear time x {s:.2f} s (segment 5) = {st*s:.0f}; limit 58 at 3000 shear times, 44 at 4000. Plan's campaign: {15000*st*s/86400:.1f} machine-days at 3000, {19500*st*s/86400:.1f} at 4000")
