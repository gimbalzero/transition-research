"""Independent pseudospectral Taylor calculation with phase quadrature."""
import numpy as np


def solve(N, phases, truncate, fourth):
    dims = (0, 1, 2)
    freq = np.rint(N*np.fft.fftfreq(N)).astype(int)
    k = np.stack(np.meshgrid(freq, freq, freq, indexing='ij'), axis=-1)
    norm = (k*k).sum(-1)
    norm[0, 0, 0] = 1
    a = np.array([[2,-2,-1], [0,3,0], [1,-2,2], [2,2,-1]])
    waves = [(1,1,0), (-1,0,1), (0,1,1), (1,-1,0)]
    keep = np.zeros(k.shape[:-1], bool)
    for w in waves:
        keep[w] = keep[tuple(-x for x in w)] = True
    average = 0j
    for phi in np.arange(phases)*2*np.pi/phases:
        init = np.zeros(k.shape, complex)
        for j, w in enumerate(waves):
            init[w] = a[j]*(np.exp(1j*phi) if j == 2 else fourth if j == 3 else 1)
            init[tuple(-x for x in w)] = init[w].conj()
        u = [init]
        for n in range(1, 4):
            rhs = np.zeros_like(init)
            # Rotational form, u cross curl u, then projection.
            for j in range(n):
                v = np.fft.ifftn(u[j], axes=dims, norm="forward")
                rot = np.fft.ifftn(1j*np.cross(k, u[n-1-j]), axes=dims, norm="forward")
                rhs += np.fft.fftn(np.cross(v, rot), axes=dims, norm="forward")
            rhs -= k*((k*rhs).sum(-1)/norm)[..., None]
            rhs[0,0,0] = 0
            if truncate:
                rhs[~keep] = 0
            u.append(rhs/n)
        x,y,z = [[a[j]@v[waves[j]] for v in u] for j in range(3)]
        average += np.convolve(np.convolve(x,y),np.conj(z))[3]/(81*phases)
    return average.imag


if __name__ == '__main__':
    for N, phases in ((11,8),(15,12)):
        for fourth in (0, 1, 1.4, 1.5, 2):
            for truncate in (True, False):
                value = solve(N, phases, truncate, fourth)
                print(N, phases, fourth, truncate, value)
                assert abs(value - (160 if truncate else 440-222*fourth**2)) < 1e-9
