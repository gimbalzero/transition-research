"""One large swirl A and N patches of small ones, solvable exactly (linear, energy kept by the exchange). python one_for_many.py
flow:   dA/dt = -nu A + (c/N) sum_j f_j u_j        du_j/dt = -g u_j - c f_j A + sqrt(2 g e0) noise_j      f_j = +-1 (the large pattern's value there)
scheme: M patches followed, dA/dt = -nu A + a c sum_m f_m u_m,   du_m/dt = -g u_m - b c f_m A + noise"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
nu, g, c, e0 = .05, 1., .6, 1.
def model(M, a, b, w):                                             # w: weight of each followed patch in the energy per volume
    n = M + 1; f = np.array([(-1.)**m for m in range(M)]); L = -g*np.eye(n); L[0, 0] = -nu; L[0, 1:] = a*c*f; L[1:, 0] = -b*c*f
    Q = np.diag([0.] + [2*g*e0]*M); R = lyap(L, -Q); up = a*c*np.sum(f*R[0, 1:]); paid = w*b*c*np.sum(f*R[0, 1:])
    return R[0, 0], R[1, 1], up, paid
def show(n, r, t): print("%-58s E_A / flow's %7.3f   small energy lost through A / flow's %7.3f   A gets %.5f, small pay %.5f" % (n, r[0]/t[0], (e0-r[1])/(e0-t[1]), r[2], r[3]))
for N in (4, 16, 64):
    t = model(N, 1/N, 1., 1/N); print("N = %d: E_A = %.5f" % (N, t[0])); show("  flow", t, t)
    show("  one patch, a = 1, b = 1 (brake and feel right)", model(1, 1, 1, 1), t)
    show("  one patch, a = 1/sqrt N, b = 1 (kick and feel right)", model(1, N**-.5, 1, 1), t)
    show("  one patch, a = 1/sqrt N, b = sqrt N (brake and kick right)", model(1, N**-.5, N**.5, 1/N), t)
    for M in (N//2, N): show("  %d patches, a = 1/M, b = 1" % M, model(M, 1/M, 1, 1/M), t)
    # twins: u+ and u- with the same noise under +A and -A; handed up: answer (u+ - u-)/2 whole, chance (u+ + u-)/2 at 1/sqrt N
    s = N**-.5; L = np.array([[-nu, c*(.5+s/2), c*(-.5+s/2)], [-c, -g, 0], [c, 0, -g]]); q = 2*g*e0; R = lyap(L, -np.array([[0, 0, 0], [0, q, q], [0, q, q]], float))
    got = c*((.5+s/2)*R[0, 1] + (-.5+s/2)*R[0, 2]); pay = c*(R[0, 1] - R[0, 2])/2; show("  twins with the same chance, answer 1, chance 1/sqrt N", (R[0, 0], (R[1, 1]+R[2, 2])/2, got, pay), t)
