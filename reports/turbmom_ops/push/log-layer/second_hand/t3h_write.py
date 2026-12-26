import numpy as np
z = dict(np.load('t3h_N96.npz'))
TS = [0.1, 0.8, 1.5]
L = ["T3h, second hand (Leocadie). s=1, T2s state, test fields f1 f2 f3 (at t) and f5, |k|=1. N=96 per component, 4186 partners (20 angles per half), 330 heights. No age step anywhere.",
     "Reading: the unit is the projector P on solenoidal fields with v(0)=0, so the partner state entering h and J is P (q r q) P: q multiplies first, then projection.", ""]
def table(title, get):
    L.append(title); L.append(f"{'t':>4} {'<f1,.f1>':>13} {'<f2,.f2>':>13} {'<f3,.f3>':>13} {'<f5,.f5>':>13}")
    for i, t in enumerate(TS):
        L.append(f"{t:>4} " + ' '.join(f'{v:13.6g}' for v in get(i)))
    L.append('')
table('(i) A=1: H, where h(tau)=tau*H', lambda i: z[f'h{i}'][0])
table('(ii) A=exp(-0.3 p r): h(0.5)', lambda i: z[f'h{i}'][1])
table('(ii) h(2)', lambda i: z[f'h{i}'][2])
table('J(0.5) (h=0, dA/dr=-N A/2)', lambda i: z['J'][i, 0])
table('J(2)', lambda i: z['J'][i, 1])
L += ["Reached (largest relative change over the three t and four fields):",
      "                                        H       h(0.5)   h(2)     J",
      "basis N=80 -> 96 (the two resolutions)  1.9e-4  1.4e-4   3.2e-4   2e-14",
      "basis N=64 -> 96                        5.6e-4  4.1e-4   9.9e-4   5e-14",
      "basis N=48 -> 96                        1.5e-3  1.1e-3   2.6e-3   5e-12",
      "angles 20 -> 28 per half (at N=64)      4.8e-5  2.0e-5   1.9e-5   -",
      "angles 14 -> 20 (at N=64)               6.5e-4  3.7e-4   2.3e-4   -",
      "radial points (at N=64), heights (13 per panel, to 1e-8)   <=1.3e-6     -",
      "",
      "0.1% is reached. The weak one is the basis for the partner state inside h (the cut's scale 0.03 has to be resolved), not the angle step and there is no age step.",
      "J needs no large basis. A first run with N=64 on too coarse an x grid was wrong by 4-6% (basis not orthonormal there); it is in t3h_coarsegrid/, not used.",
      "(The default x grid is good to 4e-8 at N=32, so the T3 runs with N=16 and 20 are not touched by that.)",
      "Programs: t3h.py (usage in its head), t3h_cmp.py, t3h_run.sh, t3h_run2.sh, t3h_write.py."]
open('t3h.txt', 'w').write('\n'.join(L)+'\n')
