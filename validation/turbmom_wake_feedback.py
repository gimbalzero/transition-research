"""Pressure-projected 3-D periodic Navier-Stokes check of the signed force."""
from math import exp

import numpy as np
from scipy.integrate import solve_ivp


def solve(cutoff, amplitude, sign, time, tolerance, mean=1.0):
    # Three-halves padding, strict size > 3*cutoff for exact retained products.
    size = 3 * cutoff + 1
    wave = np.rint(np.fft.fftfreq(size) * size).astype(int)
    k = np.array(np.meshgrid(wave, wave, wave, indexing="ij"))
    norm = np.sum(k*k, axis=0)
    retained = (np.max(abs(k), axis=0) <= cutoff) & (norm > 0)
    inverse = np.divide(1.0, norm, out=np.zeros_like(norm, float), where=retained)
    modes = np.zeros(k.shape, complex)
    for vector, direction in (
        ((0, 2, 0), (mean, 0, 0)),
        ((1, 1, 0), (1, -1, 0)),
        ((0, 1, 1), (0, 1, -1)),
        ((-1, 0, -1), (0, sign, 0)),
    ):
        assert np.dot(vector, direction) == 0
        modes[(slice(None), *vector)] = direction
        modes[(slice(None), *(-np.array(vector)))] = direction

    def nonlinear(field):
        velocity = np.fft.ifftn(field, axes=(1, 2, 3), norm="forward").real
        stress = velocity[:, None] * velocity[None, :]
        spectrum = np.fft.fftn(stress, axes=(2, 3, 4), norm="forward")
        force = -1j * np.sum(k[None, :] * spectrum, axis=1)
        return retained * (force - k * (inverse * np.sum(k * force, axis=0)))

    # Solve for the full nonlinear residual in exp(2t) u = a exp((2-|k|²)t) u0 + a² v.
    # Subtracting the linear diffusion analytically preserves the tiny split.
    def rhs(t, flat):
        residual = flat.reshape(modes.shape)
        field = np.exp((2-norm)*t) * modes + amplitude*residual
        return (exp(-2*t)*nonlinear(field) + (2-norm)*residual).ravel()

    result = solve_ivp(rhs, (0, time), np.zeros(modes.size, complex),
                       method="DOP853", rtol=tolerance, atol=tolerance*1e-3)
    assert result.success
    residual = result.y[:, -1].reshape(modes.shape)
    field = np.exp((2-norm)*time) * modes + amplitude*residual
    assert np.max(abs(np.sum(field*k, axis=0))) < 1e-12
    target = (0, 0, 2, 0)
    shell_force = -2j * sum(
        field[0, i, 1, j] * field[1, -i, 1, -j]
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))
    )
    return np.array([nonlinear(field)[target], exp(2*time)*residual[target], shell_force])


def main():
    time = 0.25
    x = exp(-2*time)
    prediction = np.array([-2 - 2*x/3 + 8*x*x/3,
                           -2*time - (1-x)/3 + 2*(1-x*x)/3])
    print("Normalized contrasts, force then streamwise velocity")
    print("Cubic prediction  %.8f %.8f" % tuple(prediction))
    for amplitude in (3e-6, 0.02):
        results = []
        for cutoff, tolerance in ((3, 1e-9), (5, 1e-11)):
            plus, minus = [solve(cutoff, amplitude, sign, time, tolerance)
                           for sign in (1, -1)]
            contrast = (plus-minus)[:2] / amplitude
            assert max(abs(contrast.imag)) < 1e-7
            results.append(contrast.real)
            print(f"a={amplitude:g} cutoff={cutoff}  {contrast[0].real:.8f} {contrast[1].real:.8f}")
        assert np.max(abs(results[0]/results[1] - 1)) < 0.02
        if amplitude * time <= 1e-6:
            for value in results:
                assert np.all(abs(value - prediction) < 0.007*np.array([time, time*time/2]))


    print("Second mean amplitude, normalized individual force at t=8")
    for cutoff, tolerance in ((3, 1e-9), (5, 1e-11)):
        for sign in (1, -1):
            force, _, shell = solve(cutoff, 1e-6, sign, 8, tolerance, mean=0.5) / 1e-6
            assert abs(force - (-0.5-sign)) < 0.01
            assert abs(shell - force) < 1e-4
            print(f"cutoff={cutoff} sign={sign:+d} full={force.real:.6f} shell={shell.real:.6f}")


if __name__ == "__main__":
    main()
