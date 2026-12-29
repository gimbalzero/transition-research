"""Q0, first half: laminar flow stays, a small swirl's energy account closes.  Seconds."""
import numpy as np
from couette import Couette

s = Couette(400, 1.75 * np.pi, 1.2 * np.pi, 8, 8, 32, push=0.0)
for _ in range(50):
    s.step(dt=0.05)
print("laminar: largest departure of the mean", np.abs(s.U).max(), " wall stress x Re", s.reading()[1] * 400)


def rate(dt, n):
    s = Couette(400, 1.75 * np.pi, 1.2 * np.pi, 12, 12, 40, push=0.0)
    s.add_noise(0.1, 3)
    for _ in range(100):
        s.step(dt=0.01)
    def total():
        B = s.basis
        y, U, _, W = s.mean()
        return s.summary()["k"] + 0.25 * np.sum(s.w * ((y + U) ** 2 + W ** 2))
    e0, r = total(), [s.reading()]
    for _ in range(n):
        s.step(dt=dt)
        r.append(s.reading())
    r = np.array(r)
    f = r[:, 5] - r[:, 4]
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return total() - e0, dt / 3 * np.sum(w * f), dt / 3 * np.sum(w * r[:, 4])


for dt, n in ((0.02, 50), (0.01, 100)):
    a, b, c = rate(dt, n)
    print(f"step {dt}: change of energy {a:.9e}, input less loss {b:.9e}, difference over loss {(a - b) / c:.1e}")
