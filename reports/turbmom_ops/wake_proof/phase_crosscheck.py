"""Independent D=0 check by solving the stationary spectral system at many phases."""

import numpy as np

K = (0, 2, 0)


def solve(a, cutoff, samples, quasilinear):
    size = 3*cutoff + 1
    grid = np.rint(size*np.fft.fftfreq(size)).astype(int)
    k = np.array(np.meshgrid(grid, grid, grid, indexing="ij"))
    norm = np.sum(k*k, axis=0)
    keep = (np.max(abs(k), axis=0) <= cutoff) & (norm > 0)
    inverse = np.divide(1., norm, out=np.zeros_like(norm, float), where=keep)
    theta = np.arange(samples)*2*np.pi/samples
    base = np.zeros((samples, *k.shape), complex)
    for index, v in ((K, (0.25, 0, 0)), ((1, 1, 0), (1, -1, 0)),
                     ((0, 1, 1), (0, 1, -1)), ((-1, 0, -1), (0, 1, 0))):
        value = np.broadcast_to(np.array(v), (samples, 3)).astype(complex)
        if index[0] < 0:
            value *= np.exp(1j*theta[:, None])
        base[:, :, *index] = value
        base[:, :, *(-np.array(index))] = value.conj()
    field = base
    for _ in range(24):
        velocity = np.fft.ifftn(field, axes=(-3, -2, -1), norm="forward").real
        stress = velocity[:, :, None] * velocity[:, None, :]
        if quasilinear:
            eddy = velocity - velocity.mean(axis=(-3, -1), keepdims=True)
            pair = eddy[:, :, None] * eddy[:, None, :]
            stress -= pair - pair.mean(axis=(-3, -1), keepdims=True)
        flux = np.fft.fftn(stress, axes=(-3, -2, -1), norm="forward")
        raw = -1j*np.sum(k[None, None, :] * flux, axis=2)
        correction = inverse * (raw - k*inverse*np.sum(k*raw, axis=1, keepdims=True))
        updated = base + a*correction
        if np.max(abs(updated-field)) < 1e-15:
            break
        field = updated
    else:
        raise RuntimeError("Steady iteration failed to converge")
    triple = field[:, 0, 1, 1, 0]*field[:, 1, -1, 0, -1]*field[:, 0, 0, 1, -1].conj()
    return 4*correction[:, 0, *K].real.mean()/a, triple.imag.mean()/a


def main():
    for cutoff, samples in ((4, 8), (5, 12)):
        checks = []
        for a in (0.02, 0.01):
            full, triple = solve(a, cutoff, samples, False)
            reduced, absent = solve(a, cutoff, samples, True)
            assert abs(absent) < 1e-10
            checks.append(np.array([(full-reduced)/a**2, triple]))
        # Remove the even O(a^2) correction after normalization.
        extrapolated = (4*checks[1] - checks[0])/3
        expected = np.array([2936872/2679075, 0.5])
        print(f"cutoff {cutoff}, phases {samples}, feedback {extrapolated[0]:.8f}, "
              f"triple {extrapolated[1]:.8f}", flush=True)
        assert np.max(abs(extrapolated - expected)) < 1e-5


if __name__ == "__main__":
    main()
