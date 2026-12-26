"""The made-up averages and memories of ../made_up.md, T2"""
import numpy as np


def fields(x):
    """f_j as [j, 3, x], local frame (along, up, across), and their derivatives in x"""
    e = np.exp
    V = np.array([x * e(-x), x**2 * e(-x / 2) / 2, 0 * x, 0.6 * x * e(-0.7 * x)])
    V1 = np.array([(1 - x) * e(-x), (x - x**2 / 4) * e(-x / 2), 0 * x, 0.6 * (1 - 0.7 * x) * e(-0.7 * x)])
    V2 = np.array([(x - 2) * e(-x), (1 - x + x**2 / 8) * e(-x / 2), 0 * x, 0.6 * (0.49 * x - 1.4) * e(-0.7 * x)])
    W = np.array([e(-x) * (1 + x / 2), -0.7j * x * e(-x / 2), (1 + x) ** -2.0, 0.5j * e(-1.4 * x)])
    W1 = np.array([-e(-x) * (0.5 + x / 2), -0.7j * (1 - x / 2) * e(-x / 2), -2 * (1 + x) ** -3.0, -0.7j * e(-1.4 * x)])
    return np.stack([1j * V1, V + 0j, W], 1), np.stack([1j * V2, V1 + 0j, W1], 1)


def turn(t, smooth=True):
    """factors on W_j: T2s (smooth across k_z = 0 and k_x = 0) or T2"""
    return np.array([np.sin(t), np.sin(2 * t), 1 + 0 * t, np.sin(2 * t)]) if smooth else np.ones((4,) + np.shape(t))


def shares_s(t):
    return np.array([1 + 0 * t, 0.5 + 0.3 * np.cos(t) ** 2, 0.4 + 0.4 * np.sin(t) ** 2, 0.3 + 0 * t])


def shares(t):
    """g_j for 0 <= t < pi"""
    return np.array([1 + 0 * t, 0.5 + 0.3 * np.cos(t) ** 2, 0.4 + 0.4 * np.sin(t) ** 2, 0.3 + 0.2 * np.sin(t) * np.cos(t)])


fade = lambda s: np.exp(-0.4 * s - 0.1 * s**2)                           # of the memory, s = p tau
cut = lambda p: p**4 / (p**4 + 0.03**4)
