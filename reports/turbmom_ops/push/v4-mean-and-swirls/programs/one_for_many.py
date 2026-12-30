"""One large swirl A and N patches of small ones, solvable exactly (linear, energy kept by the exchange). python one_for_many.py
flow:   dA/dt = -nu A + (c/N) sum_j f_j u_j        du_j/dt = -g u_j - c f_j A + sqrt(2 g e0) noise_j      f_j = +-1 (the large pattern's value there)
scheme: M patches followed, dA/dt = -nu A + c sum_m a_m f_m u_m,   du_m/dt = -g u_m - b_m c f_m A + noise, noises with correlations C
energy per volume: A^2/2 + sum_m w_m u_m^2/2; the exchange keeps it at every instant if w_m b_m = a_m; weight not used sits on idle patches"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
nu, g, c, e0 = .05, 1., .6, 1.
def model(a, b, f, C=None):
    a, b, f = map(np.asarray, (a, b, f)); M = len(a); C = np.eye(M) if C is None else C; w = a/b
    L = -g*np.eye(M+1); L[0, 0] = -nu; L[0, 1:] = c*a*f; L[1:, 0] = -c*b*f; Q = np.zeros((M+1, M+1)); Q[1:, 1:] = 2*g*e0*C
    R = lyap(L, -Q); each = e0 - np.diag(R)[1:]                    # what each followed patch has lost through A
    return dict(EA=R[0, 0], got=c*np.sum(a*f*R[0, 1:]), paid=c*np.sum(w*b*f*R[0, 1:]), loss=np.sum(w*each), each=each, w=w)
def show(n, r, t): print("  %-52s E_A %6.2f | A gets %6.2f, small pay %6.2f | small energy lost, whole volume %6.2f, each followed patch %s" % (n, r["EA"]/t["EA"], r["got"]/t["got"], r["paid"]/t["got"], r["loss"]/t["loss"], " ".join("%.2f" % x for x in r["each"][:2]/t["loss"])))
print("all numbers over the flow's own")
for N in (4, 16, 64):
    s = N**-.5; f = lambda M: (-1.)**np.arange(M); t = model(np.ones(N)/N, np.ones(N), f(N)); print("N = %d" % N); show("flow", t, t)
    show("one: a = 1, b = 1 (brake, feel)", model([1.], [1.], [1.]), t); show("one: a = 1/sqrt N, b = 1 (kick, feel)", model([s], [1.], [1.]), t); show("one: a = 1/sqrt N, b = sqrt N (brake, kick)", model([s], [1/s], [1.]), t)
    M = N//2; show("%d strangers: a = 1/M, b = 1" % M, model(np.ones(M)/M, np.ones(M), f(M)), t)
    show("twins: same chance under +A and -A, w = (1 +- s)/2", model([(1+s)/2, (1-s)/2], [1., 1.], [1., -1.], np.ones((2, 2))), t)
    r = 2/N - 1; show("two patches, chances correlated %.3f" % r, model([.5, .5], [1., 1.], [1., 1.], np.array([[1, r], [r, 1]])), t)
print("twins whose chances agree only in part (correlation rho), N = 16, same weights:"); s = .25; t = model(np.ones(16)/16, np.ones(16), (-1.)**np.arange(16))
for rho in (1., .99, .95, .9, .5, 0.): show("rho = %.2f" % rho, model([(1+s)/2, (1-s)/2], [1., 1.], [1., -1.], np.array([[1, rho], [rho, 1]])), t)
print("the judge's weights, set by rho, (1 +- sqrt(1 - 2(1 - 1/N)/(1 + rho)))/2; they exist for rho >= 1 - 2/N:")
for N in (4, 16, 64):
    t = model(np.ones(N)/N, np.ones(N), (-1.)**np.arange(N))
    for rho in (1., 1 - 1/N, 1 - 2/N): q = max(0., 1 - 2*(1 - 1/N)/(1 + rho))**.5; show("N = %d, rho = %.4f, weights %.3f %.3f" % (N, rho, (1+q)/2, (1-q)/2), model([(1+q)/2, (1-q)/2], [1., 1.], [1., -1.], np.array([[1, rho], [rho, 1]])), t)
