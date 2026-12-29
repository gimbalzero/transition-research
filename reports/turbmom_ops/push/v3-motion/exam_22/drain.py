"""Energy that small swirls take from their carriers to t = 1.2, beside what they have left (../exam_22.md, 3b).  By hand: sigma of the pair closure on flow C (endless_box.md 8b)
as momentum per unit of weak shear, trapezoid in time, times the carriers' mean squared vorticity 3 V^2 k_b^2.  The carriers' own fall is left out, so upper figures.
4 pi: my first design's 26 waves; 12 pi: Hallveig's 32 waves (yardstick/plan_D.md), mean k^2 = 2.44 q^2, q = 1/6."""
s, dt = [0, 0.1230, 0.17516, 0.1850], 0.4
I = dt * sum((a + b) / 2 for a, b in zip(s, s[1:]))
left = 1.5 * 0.3620
print(f"integral {I:.3f}, left {left:.3f}")
for box, k2 in (("4 pi", 0.519), ("12 pi", 2.44 / 36)):
    print(box, f"mean k_b^2 {k2:.4f}", [f"V {V}: {I * 3 * V * V * k2 / left:.0%}" for V in (1, 2, 3)])
